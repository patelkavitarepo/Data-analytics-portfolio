"""D013 descriptive plots; all points retained, no reliability classification."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from daily_study.bias_diagnostics import MODELS, POLICIES, summary

COLORS = {"M0": "#526f88", "M1": "#168078", "M2": "#c57445"}
BANDS = ["<=2014q10", "q10-q25", "q25-q50", "q50-q75", "q75-q90", ">2014q90"]


def distance_evidence(pred):
    rows = []
    for policy in POLICIES:
        f = pred[(pred.policy == policy) & pred.headline]
        for model in ("M1", "M2"):
            error = f[model] - f.actual
            for view, col in [("own7", "own_distance_" + model), ("all_model_features", "distance_" + model)]:
                d = f[col].to_numpy()
                for group, mask in [("all", np.ones(len(f), bool)), ("underprediction", (error < 0).to_numpy()),
                                    ("overprediction", (error > 0).to_numpy()), ("equal", (error == 0).to_numpy())]:
                    b = f.loc[mask]
                    if not len(b):
                        rows.append(dict(policy=policy, model=model, distance_view=view, error_group=group, n=0))
                        continue
                    rows.append(dict(policy=policy, model=model, distance_view=view, error_group=group,
                                     distance_median=float(np.median(d[mask])),
                                     distance_q90=float(np.quantile(d[mask], .9)),
                                     distance_q99=float(np.quantile(d[mask], .99)),
                                     distance_max=float(d[mask].max()), **summary(b.actual, b[model])))
    return rows


def save(fig, path):
    fig.text(.01, .005, "Saved 2015 internal forecasts • descriptive associations, not causation • no v1.0 forecasts changed",
             fontsize=8, color="#526070")
    fig.tight_layout(rect=(0, .035, 1, .96))
    fig.savefig(path, dpi=150)
    plt.close(fig)


def make_plots(pred, tables, output):
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    stocks = pd.DataFrame(tables["stocks"])
    metrics = pd.DataFrame(tables["metrics"])
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    for policy in POLICIES:
        style = "-" if policy == "conservative" else "--"
        for model in MODELS:
            b = stocks[(stocks.policy == policy) & (stocks.model == model)]
            x = np.sort(b.bias.to_numpy()) * 100
            axes[0].plot(x, np.arange(1, len(x) + 1) / len(x), style, color=COLORS[model], label=f"{model} · {policy}")
            u = np.sort([r["under"] for r in b.sums])[::-1]
            axes[1].plot(np.arange(1, len(u) + 1) / len(u), np.cumsum(u) / u.sum(),
                         style, color=COLORS[model])
    axes[0].axvline(0, color="gray", lw=1)
    axes[0].set(xlabel="Per-stock mean signed error (volatility pp)", ylabel="Fraction of stocks",
                title="Underprediction across stocks")
    axes[0].legend(fontsize=8)
    axes[1].plot([0, 1], [0, 1], ":", color="gray")
    axes[1].set(xlabel="Fraction of stocks, ordered by total underprediction",
                ylabel="Cumulative share of underprediction magnitude", title="Concentration, not a stock reliability ranking")
    fig.suptitle("Stock-level bias and loss concentration")
    save(fig, output / "stock-bias.png")

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    for j, policy in enumerate(POLICIES):
        for i, scope in enumerate(("quarter", "context")):
            b = metrics[(metrics.policy == policy) & (metrics.scope == scope)]
            groups = sorted(b.group.unique())
            for k, model in enumerate(MODELS):
                y = b[b.model == model].set_index("group").loc[groups, "bias"].to_numpy() * 100
                axes[i, j].bar(np.arange(len(groups)) + (k - 1) * .24, y, .24, label=model, color=COLORS[model])
            axes[i, j].axhline(0, color="gray", lw=1)
            axes[i, j].set_xticks(np.arange(len(groups)), [g.replace("origin_broad_decline", "Origin broad decline") for g in groups])
            axes[i, j].set(title=f"{policy.title()} · {scope}", ylabel="Signed bias (volatility pp)")
            axes[i, j].legend()
    fig.suptitle("Quarter and origin-time context: negative means average underprediction")
    save(fig, output / "quarter-context.png")

    fig, axes = plt.subplots(2, 2, figsize=(13, 8))
    for i, policy in enumerate(POLICIES):
        b = metrics[(metrics.policy == policy) & (metrics.scope == "outcome")]
        for model in MODELS:
            m = b[b.model == model].set_index("group").loc[BANDS]
            axes[i, 0].plot(range(6), m.under_total_share, "o-", color=COLORS[model], label=model)
        axes[i, 0].plot(range(6), m.row_share, "k--", label="Observation share")
        m = b[b.model == "M2"].set_index("group").loc[BANDS]
        for label, col in [("Absolute loss", "absolute_loss_share"), ("Squared loss", "squared_loss_share"),
                           ("Squared percentage loss", "squared_percentage_loss_share")]:
            axes[i, 1].plot(range(6), m[col], "o-", label=label)
        for j in range(2):
            axes[i, j].set_xticks(range(6), BANDS, rotation=20)
            axes[i, j].set(ylabel="Share of full-sample loss", title=f"{policy} · " + ("underprediction" if j == 0 else "M2 metric weighting"))
            axes[i, j].legend(fontsize=8)
    fig.suptitle("Retrospective outcome bands — boundaries fixed from 2014, not usable origin-time warnings")
    save(fig, output / "outcome-contributions.png")

    f = pred[(pred.policy == "conservative") & pred.headline]
    error = (f.M2 - f.actual) * 100
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    for ax, col, label in zip(axes.ravel(),
                             ["rv20", "market_rv20", "market_return", "market_down_breadth"],
                             ["Own 20-session variation", "Market 20-session variation", "Median donor return", "Donor downside breadth"]):
        x = f[col] * (1 if col == "market_down_breadth" else 100)
        im = ax.hexbin(x, error, gridsize=50, bins="log", mincnt=1, cmap="viridis")
        ax.axhline(0, color="gray", lw=1)
        ax.set(xlabel=label + (" (fraction)" if col == "market_down_breadth" else " (pp)"),
               ylabel="M2 signed error (volatility pp)")
        fig.colorbar(im, ax=ax, label="Count (log color scale)")
    fig.suptitle("Origin-time conditions and subsequent errors · M2 conservative · every headline observation")
    save(fig, output / "origin-context.png")

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    for ax, model, column, label in [(axes[0, 0], "M1", "own_distance_M1", "M1 · own 7 inputs"),
                                      (axes[0, 1], "M2", "own_distance_M2", "M2 · own 7 inputs"),
                                      (axes[1, 0], "M2", "distance_M2", "M2 · all 11 inputs")]:
        im = ax.hexbin(np.log1p(f[column]), (f[model] - f.actual) * 100,
                       gridsize=50, bins="log", mincnt=1, cmap="viridis")
        ax.axhline(0, color="gray", lw=1)
        ax.set(title=label, xlabel="log(1 + max absolute training-scaled input)", ylabel="Signed error (volatility pp)")
        fig.colorbar(im, ax=ax, label="Count (log color scale)")
    order = np.argsort(f.distance_M2.to_numpy(), kind="stable")
    e = (f.M2 - f.actual).to_numpy()[order]
    y = f.actual.to_numpy()[order]
    for label, loss in [("Underprediction magnitude", np.maximum(-e, 0)),
                        ("Overprediction magnitude", np.maximum(e, 0)),
                        ("Squared percentage loss", (e / y) ** 2)]:
        axes[1, 1].plot(np.arange(1, len(e) + 1) / len(e), np.cumsum(loss) / loss.sum(), label=label)
    axes[1, 1].plot([0, 1], [0, 1], ":", color="gray")
    axes[1, 1].set(xlabel="Fraction of rows in ascending M2 all-input distance",
                   ylabel="Cumulative loss share", title="Continuous distance ordering · conservative")
    axes[1, 1].legend(fontsize=8)
    fig.suptitle("Saved training-scale distance ≠ exact training-range breach or validated reliability signal")
    save(fig, output / "distance-evidence.png")

    u = pd.DataFrame(tables["uncertainty"])
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    for j, policy in enumerate(POLICIES):
        for k, model in enumerate(MODELS):
            for length, shift in [(20, -.08), (60, .08)]:
                row = u[(u.policy == policy) & (u.model == model) & (u.scope == "headline") &
                        (u.metric == "bias") & (u.block_length == length)].iloc[0]
                point = metrics[(metrics.policy == policy) & (metrics.model == model) & (metrics.scope == "headline")].bias.iloc[0] * 100
                axes[j].plot([k + shift, k + shift], [row.lower * 100, row.upper * 100], color=COLORS[model],
                             lw=3 if length == 20 else 1, linestyle="-" if length == 20 else "--")
                axes[j].scatter(k + shift, point, color=COLORS[model], marker="o" if length == 20 else "s")
        axes[j].axhline(0, color="gray", lw=1)
        axes[j].set_xticks(range(3), MODELS)
        axes[j].set(title=policy.title(), ylabel="Signed bias (volatility pp)")
    fig.suptitle("Descriptive 95% calendar-block intervals · thick/round: 20 sessions; thin/square: 60")
    save(fig, output / "bias-uncertainty.png")
