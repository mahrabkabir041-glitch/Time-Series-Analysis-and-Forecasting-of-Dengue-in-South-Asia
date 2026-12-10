import json
C = "/home/user/work/cells/"; M = C + "md2/"
nb = json.load(open("/home/user/work/final/base_round1.ipynb"))
cells = nb["cells"]
def md(t): return dict(cell_type="markdown", metadata={}, source=t)
def code(t): return dict(cell_type="code", metadata={}, outputs=[], execution_count=None, source=t)
def rf(p): return open(p).read().rstrip() + "\n"
src = lambda i: "".join(cells[i]["source"])
def setsrc(i, t): cells[i]["source"] = t
def rep(i, a, b):
    s = src(i); assert a in s, (i, a[:60]); setsrc(i, s.replace(a, b))

# ---------- figure readability
rep(2, 'plt.rcParams.update({"figure.dpi": 100, "axes.grid": True, "grid.alpha": 0.3, "savefig.bbox": "tight"})',
    'plt.rcParams.update({"figure.dpi": 100, "axes.grid": True, "grid.alpha": 0.3, "savefig.bbox": "tight",\n'
    '                     "font.size": 12, "axes.titlesize": 13, "axes.labelsize": 12, "xtick.labelsize": 11, "ytick.labelsize": 11,\n'
    '                     "legend.fontsize": 10, "lines.linewidth": 1.8})')
rep(4, 'def save_fig(fig, name, dpi=150):\n    fig.savefig(os.path.join(FIG_DIR, f"{name}.png"), dpi=dpi)',
    'def save_fig(fig, name, dpi=150):\n    fig.savefig(os.path.join(FIG_DIR, f"{name}.png"), dpi=dpi)\n'
    '    st = fig._suptitle                     # journal version: no title inside the image (the caption carries it), 300 dpi\n'
    '    if st is not None:\n        st.set_visible(False); fig.savefig(os.path.join(FIG_DIR, f"{name}_nt.png"), dpi=300); st.set_visible(True)')
rep(84, 'axes[0, 0].legend(fontsize=8)', 'axes[0, 0].legend(fontsize=10)\nfor a_ in axes[:, 0]:\n    a_.set_ylabel("Monthly cases")')
for i in [86, 88, 93, 96]:
    rep(i, 'ax[0].legend(fontsize=8, loc="upper left")',
        'ax[0].legend(fontsize=10, loc="upper left")\nax[0].set_ylabel("Monthly cases"); ax[1].set_ylabel("Monthly cases (symlog axis)")')
rep(23, 'fig.suptitle("Figure 4.3.', 'axes[0, 0].set_ylabel("Monthly cases"); axes[1, 0].set_ylabel("% of annual cases")\nfig.suptitle("Figure 4.3.')

# ---------- section 8.4: correct the claim that the "CV only" rules use no test data
rep(62, 'The two "CV only" rules use no test-set information at all.',
    'Note (second review): the rolling-origin windows of the "CV only" rules overlap the test period, so these rules are **not** free of test-set information; a strictly training-only selection is given in Section 8.5.')
rep(63, "# The family is recomputed under alternative rules, including two that use no test-set information at all\n# (rolling-origin CV inside the training period only, with and without the residual gate).",
    "# The family is recomputed under alternative rules. NOTE: the rolling-origin CV windows overlap the test period, so the\n# 'CV only' rules still use test-period data; the strictly training-only selection is in Section 8.5.")
rep(63, '"CV only, no test data (5)"', '"CV only (windows overlap test period) (5)"')
rep(64, "The rule that uses only rolling-origin CV inside the training data (no test data) and keeps the gate also selects SARIMA.",
    "The rule that uses only rolling-origin CV and keeps the gate also selects SARIMA, but its CV windows overlap the test period; the strictly training-only selection is in Section 8.5.")

# ---------- section 9.4: reassessed conclusion
s73 = src(73)
cut = s73.index("Better reporting probably explains part of the increase")
setsrc(73, s73[:cut] + """**Reassessment (second review).** These checks are weaker than they first appear, and the earlier conclusion that reporting "does not explain most" of the increase is withdrawn.
* The step terms are uninformative: the 95% interval of the October 2021 multiplier spans almost three orders of magnitude, so the data neither confirm nor exclude a reporting step.
* The timing argument excludes only the October 2021 change of OpenDengue source as the cause of the 2019 rise. It says nothing about gradual changes in how many hospitals report to DGHS.
* The seasonal-profile argument assumes that a reporting change raises every month by the same factor. That is doubtful: if reporting becomes more complete mainly during epidemics, when attention and testing increase, a reporting change would also inflate peak months more than off-season months.
* Section 3.3 shows that OpenDengue reproduces the published DGHS totals, so the shift is not an artefact of the data compilation. No data were available on the number of reporting hospitals or on testing over time.

How much of the post-2019 rise reflects changes in surveillance is therefore **unknown**. All statements about the level of dengue in Bangladesh assume that reporting was broadly stable within each period. They mainly affect the training/test level ratio and the long-range scenarios, not the seasonal timing, which is the same in every period. Separating the two would need sub-national, laboratory or hospital-census data.
""")

# ---------- key results
rep(102, 'json.dump(key,', '''key["comparability_opendengue_dghs"] = comp_tab[["series_total", "DGHS_published", "difference_pct"]].round(2).to_dict("index")
key["primary_selection_training_only"] = dict(selected=PRIMARY_FAMILY, without_gate=PRIMARY_NO_GATE, case_scale=PRIMARY_CASES,
                                              table=pr_sum.round(2).to_dict("index"))
key["backtest_probabilistic_timing"] = bt_tab.round(3).to_dict("index")
key["prospective_probabilistic"] = pros_prob.round(3).to_dict("records")
key["prospective_peak_onset"] = pros_pk.to_dict("records")
key["news_months_sensitivity"] = news_tab.round(2).to_dict("records")
json.dump(key,''')

# ---------- summary and conclusion
rep(103, "Part of the Bangladesh shift could reflect reporting changes, but the shift began in 2019, before the 2021 change in source and case definition, and the peak grew about twice as fast as the off-season (Section 9.4).",
    "How much of the Bangladesh shift reflects changes in surveillance cannot be determined from national data (Sections 3.3 and 9.4).")
rep(103, "* **RQ5 – counts versus rates.**",
    "* **Training-only selection (T24d–T24f).** With every CV window inside the training period, SARIMA is selected again: it ties with ARIMA on mean log-RMSE rank (2.2), is the only family that passes the residual gate in all five seasonal series and the only one that beats the seasonal-naive benchmark in all five.\n* **RQ5 – counts versus rates.**")
rep(103, "* **Climate (T27g–T27h).**",
    "* **Probabilistic scores and timing (T41–T42b).** On the log-scale WIS Prophet is best for Bangladesh in the back-test and prospectively; on the case-scale WIS SARIMA is best prospectively. All seasonal models placed the peak within about 1–2 months (back-test mean absolute error 1.2–1.7 months; ARIMA 3.5). Prospectively SARIMA placed the peak in October in 2025 and 2026, as observed on official data. Peak size was missed by up to a factor of 3.8.\n* **News-sourced months (T43–T43c).** Excluding them changes no conclusion; only the month of the 2025 peak depends on them (October on official data, November with the news figure).\n* **Climate (T27g–T27h).**")
rep(104, "Univariate models capture the seasonal timing well,", "Univariate models capture the seasonal timing to within about one to two months,")
rep(104, "**Main limitations.**", "In the second revision the model was re-selected using the training data only, and the forecasts were scored by the weighted interval score and by peak-timing and onset errors. These analyses did not change the choice of SARIMA, but they show that its advantage lies in residual adequacy and robustness, not in accuracy. On the log scale Prophet's probabilistic forecasts of Bangladesh were better.\n\n**Main limitations.**")
rep(104, "and four months of 2025 still taken from news reports of DGHS figures.",
    "four months of 2025 still taken from news reports of DGHS figures (no conclusion depends on them, Section 10.10); and an unknown contribution of surveillance changes to the post-2019 rise (Section 9.4).")

# ---------- revisions list in the introduction
setsrc(0, src(0).rstrip() + """

### 0.7 Second revision (December 2026)
* **Selection without the test set (Section 8.5).** All CV windows lie inside the training period; the earlier "CV only" rules are corrected (their windows overlapped the test period).
* **Probabilistic and timing scores (Section 10.9).** Weighted interval score, interval width, peak-timing and onset errors.
* **News-sourced months (Section 10.10).** Every prospective result is recomputed without them.
* **Comparability of OpenDengue and DGHS (Section 3.3).** Sources by period and comparison with published DGHS totals.
* **Reporting artefact (Section 9.4).** The conclusion is weakened: the reporting share of the rise is unknown.
* **Figures.** Larger fonts, axis labels, and journal versions without embedded titles.
""")

# ---------- insert new cells (bottom first)
ins = []
ins.append((101, [md(rf(M + "h_probpeak.md")), code(rf(C + "c_probpeak.py")), md(rf(M + "i_probpeak.md")),
                  md(rf(M + "h_news.md")), code(rf(C + "c_news.py")), md(rf(M + "i_news.md"))]))
ins.append((65, [md(rf(M + "h_select2.md")), code(rf(C + "c_select2.py")), md(rf(M + "i_select2.md"))]))
ins.append((13, [md(rf(M + "h_compare.md")), code(rf(C + "c_compare.py")), md(rf(M + "i_compare.md"))]))
for pos, new in sorted(ins, key=lambda x: -x[0]):
    cells[pos:pos] = new
assert cells[13]["source"].startswith("### 3.3") and "## 4. Descriptive" in "".join(cells[16]["source"])
nb["cells"] = cells
json.dump(nb, open("/home/user/work/final/dengue_south_asia_final_analysis.ipynb", "w"), indent=1)
print(len(cells), "cells")
