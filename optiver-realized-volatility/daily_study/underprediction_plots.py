"""Visualize saved D014 audit quantities; no new model or calibration."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def save(fig, path):
    fig.text(.01, .012, "Existing saved records only • exploratory • no new empirical probe or causal percentage attribution",
             fontsize=8, color="#536273")
    fig.tight_layout(rect=(0, .05, 1, .92))
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_audit(saved, tuning, output):
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    colors = {"M1": "#168078", "M2": "#c57445"}
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    t = pd.DataFrame(tuning)
    for model in ["M1", "M2"]:
        b = t[t.model == model].sort_values("alpha")
        axes[0].plot(b.alpha, b.bias*100, "o-", label=model, color=colors[model])
        axes[1].plot(b.alpha, b.rmspe, "o-", label=model, color=colors[model])
    for ax in axes:
        ax.set_xscale("log")
        ax.set_xlabel("Original tested alpha")
        ax.legend()
    axes[0].set(ylabel="Signed bias (five-session volatility pp)", title="Saved bias, not a new calibration")
    axes[1].set(ylabel="RMSPE (ratio)", title="Original pooled 2014 tuning")
    fig.suptitle("Existing tuning sensitivity · both policies and folds pooled · no row-level uncertainty available")
    save(fig, output/"original-tuning.png")

    h = pd.DataFrame(saved)
    head = h[h.scope == "headline"].copy()
    labels = [f"{r.model}\n{r.policy}" for r in head.itertuples()]
    x = np.arange(len(head))
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    for offset, col, label, color in [
        (-.24, "mean_intercept_reference", "exp(saved intercept) reference", "#7891a8"),
        (0, "mean_saved_forecast", "Existing forecast", "#168078"),
        (.24, "mean_actual", "Realized target", "#c57445")]:
        axes[0].bar(x+offset, head[col]*100, .24, label=label, color=color)
    for offset, col, label, color in [
        (-.24, "reference_gap", "Reference minus actual", "#7891a8"),
        (0, "slope_lift", "Saved forecast minus reference", "#168078"),
        (.24, "existing_bias", "Existing signed bias", "#c57445")]:
        axes[1].bar(x+offset, head[col]*100, .24, label=label, color=color)
    for ax in axes:
        ax.set_xticks(x, labels)
        ax.legend(fontsize=8)
        ax.axhline(0, color="gray", lw=1)
    axes[0].set(ylabel="Five-session variation (percent)", title="Means on the same saved headline rows")
    axes[1].set(ylabel="Five-session volatility pp", title="Algebraic identity, not identified causal components")
    fig.suptitle("Saved-intercept reference is neither an alternative benchmark nor conditional mean volatility")
    save(fig, output/"saved-fit-terms.png")

    fig, axes = plt.subplots(2, 2, figsize=(12, 7))
    for i, policy in enumerate(["narrow", "conservative"]):
        for j, model in enumerate(["M1", "M2"]):
            b = h[(h.scope == "quarter") & (h.policy == policy) & (h.model == model)].sort_values("group")
            for col, label in [("reference_gap", "Reference minus actual"),
                               ("slope_lift", "Saved forecast minus reference"), ("existing_bias", "Existing bias")]:
                axes[i, j].plot(b.group, b[col]*100, "o-", label=label)
            axes[i, j].axhline(0, color="gray", lw=1)
            axes[i, j].set(title=f"{model} · {policy}", ylabel="Volatility pp")
            axes[i, j].legend(fontsize=8)
    fig.suptitle("Quarterly saved-fit identities · correlated terms and changing training/data conditions")
    save(fig, output/"quarterly-fit-terms.png")
