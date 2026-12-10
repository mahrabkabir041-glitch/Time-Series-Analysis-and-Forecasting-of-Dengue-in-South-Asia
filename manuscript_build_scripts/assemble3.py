# Round 3 (third review): three short sections and text changes. No existing computation is changed.
import json
fn = "/home/user/work/final/dengue_south_asia_final_analysis.ipynb"
nb = json.load(open("/home/user/work/final/pre_round3.ipynb")); cells = nb["cells"]
src = lambda c: "".join(c["source"])
rd = lambda p: open(p).read().strip() + "\n"
M = "/home/user/work/cells3/md/"; C = "/home/user/work/cells3/"
md = lambda t: dict(cell_type="markdown", metadata={}, source=t)
code = lambda t: dict(cell_type="code", metadata={"jupyter": {"source_hidden": True}, "collapsed": False, "tags": ["hide-input"]},
                      execution_count=None, outputs=[], source=t)

def rep(i, old, new):
    s = src(cells[i]); assert old in s, (i, old[:60]); cells[i]["source"] = s.replace(old, new)

# ---------- text edits (indices refer to pre_round3) ----------
rep(0, "# Dengue in South Asia, 2010–2025: time-series analysis and forecasting\n**Bangladesh, India, Nepal and Sri Lanka, with a prospective check of the Bangladesh forecast to October 2026**",
    "# Prospective evaluation of national dengue forecasts in Bangladesh, with a South Asian comparison\n**Time-series analysis of Bangladesh, India, Nepal and Sri Lanka, 2010–2025, and a check of the Bangladesh forecast against official data to October 2026**")
rep(0, """| Which model was selected? | **SARIMA(1,0,0)(0,1,1)₁₂**: the only model with white-noise residuals and a gain over the seasonal benchmark in all five seasonal series. Its accuracy advantage is small. |
| Does it forecast the **timing** of the season? | Yes, to within about 1–2 months. It placed the 2025 and 2026 peaks in October, as observed. |
| Does it forecast the **size** of the season? | No. 2025 was close to the forecast (102,862 cases vs a median of 119,745), but January–October 2026 was 2.3 times the forecast. |
| Are the prediction intervals honest? | Yes, every official month fell inside the 80% interval, but the intervals are very wide (a factor of about 100). |
| Updated outlook | About 190,000 cases in 2026; 2027 is given as two scenarios (SARIMA 142,000, Prophet 538,000). |""",
"""| Which model was selected? | **SARIMA(1,0,0)(0,1,1)₁₂**, because it was the only model with white-noise residuals and a gain over the seasonal benchmark in all five seasonal series. **No model dominates on accuracy**: ARIMA ties on point accuracy and Prophet has the best log-scale probabilistic score for Bangladesh. |
| Does it forecast the **timing** of the season? | Approximately, to within about 1–2 months in the back-test. In 2025 it forecast October; October was the largest official month, but the news-reported November figure was larger, so the forecast was within one month. In 2026 October is the largest month **so far**; the peak cannot be confirmed because data end in October. |
| Does it forecast the **size** of the season? | No. Size = total cases in the year (or January–October). 2025 was close to the forecast (102,862 cases vs a median of 119,745), but January–October 2026 was 2.3 times the forecast. |
| How useful are the prediction intervals? | They contained every official month, but they are very wide (the 80% limits differ by a factor of about 120), and 15 related months cannot show that they are well calibrated. |
| Updated outlook | About 190,000 cases in 2026. For 2027 only two **conditional scenarios** are given (SARIMA 142,000 if no trend, Prophet 538,000 if the trend continues), not a prediction. |""")
rep(0, "(numbered T01–T43)", "(numbered T01–T44)")
rep(57, "SARIMA is selected.", "SARIMA is selected for residual adequacy and consistency; no model dominates on accuracy (8.6, 8.7).")
rep(83, "### 9.6 Climate covariates\n", "### 9.6 Climate covariates (exploratory)\nThis analysis is exploratory: national averages of reanalysis climate, few pre-specified lags, and no adjustment for the number of lag combinations tried.\n\n")
rep(104, "### 10.8 Climate covariates in the prospective period (Bangladesh)", "### 10.8 Climate covariates in the prospective period (Bangladesh, exploratory)")
rep(100, "WHO's ISO-week total (105,276) is slightly higher because it is counted by week.", "WHO's ISO-week total (105,276) is 2.4% higher; it covers a slightly different period and probably later reports (Section 10.11).")
rep(100, "Neither model predicted the year-to-year change, and the intervals were honest but very wide.", "Neither model predicted the year-to-year change. The intervals contained every official month but were very wide; with 15 related months this does not show that they are well calibrated (if the months were independent, the chance that all 15 fall inside a correct 80% interval would be 0.8¹⁵ ≈ 0.035, which rather suggests intervals that are too wide).")
rep(109, "Intervals this wide are honest about the uncertainty, but they are of limited use for planning beds or supplies.", "Intervals this wide rarely miss, but they are of limited use for planning beds or supplies.")
rep(109, "Prospectively, SARIMA placed the peak in October in both 2025 and 2026, matching the largest official month in each year, while Prophet, the negative-binomial and the state-space models placed it one month early (September). In 2025 the largest month was November according to the news-sourced DGHS figure. The 2026 peak is censored, because data end in October 2026.",
    "Prospectively, SARIMA forecast the peak in October in both 2025 and 2026, and Prophet, the negative-binomial and the state-space models forecast September. In 2025 the largest **official** month was October, but the news-reported DGHS figure for November was larger, so SARIMA's forecast peak was within one month of the observed peak, not exact. In 2026 October is only the **largest month observed to date**: the series ends in October, so the seasonal peak is not yet confirmed (right-censored).")
rep(109, "The models forecast the timing of the Bangladesh season to within about one to two months, but not the size of the epidemic. That is the main forecasting finding of this study.",
    "The models forecast the timing of the Bangladesh season to within about one to two months, but not the size of the epidemic. That is the main forecasting finding of this study. Which scale matters depends on the use: the case scale for planning hospital capacity (large months dominate), the log scale for judging whether the seasonal pattern and timing are right (every month counts).")
rep(112, "Only the month of the 2025 peak depends on them: October on official data, November if the news figure is used.", "Only the month of the 2025 peak depends on them: October on official data, November if the news figure is used.")
rep(115, "(table numbers T01–T43 refer", "(table numbers T01–T44 refer")
rep(115, "* **Training-only selection (T24d–T24f).** With every CV window inside the training period, SARIMA is selected again: it ties with ARIMA on mean log-RMSE rank (2.2), is the only family that passes the residual gate in all five seasonal series and the only one that beats the seasonal-naive benchmark in all five.",
    "* **Training-only selection (T24d–T24f).** With every CV window inside the training period, SARIMA is selected again: it ties with ARIMA on mean log-RMSE rank (2.2), is the only family that passes the residual gate in all five seasonal series and the only one that beats the seasonal-naive benchmark in all five.\n* **Weighting and multiple testing (T24g, T20b).** Weighting countries equally or using one resolution per country does not change the choice; without the residual gate ARIMA and SARIMA tie. After Holm adjustment 9 of 90 Diebold–Mariano tests remain significant, mostly one-step SARIMA gains. No model dominates on accuracy.")
rep(115, "Prospectively SARIMA placed the peak in October in 2025 and 2026, as observed on official data. Peak size was missed by up to a factor of 3.8.",
    "Prospectively SARIMA forecast October in both years: within one month of the observed 2025 peak (October official, November news-reported) and equal to the largest 2026 month to date (the 2026 peak is not yet confirmed). Peak size was missed by up to a factor of 3.8.")
rep(115, "* **Climate (T27g–T27h).**", "* **Sources (T44, T44b).** 15 of 19 prospective months are official; the 2025 total agrees with DGHS to one case and is 2.4% below the WHO ISO-week total.\n* **Climate, exploratory (T27g–T27h).**")
rep(115, "Every official month fell inside both models' 80% intervals.", "Every official month fell inside both models' 80% intervals, but the intervals are very wide and 15 related months cannot establish calibration.")
rep(116, "Univariate models capture the seasonal timing to within about one to two months, but in these series",
    "In the evaluated national surveillance series, seasonal models captured recurring temporal patterns more consistently than they anticipated changes in epidemic magnitude. Univariate models capture the seasonal timing to within about one to two months, but in these series")
rep(116, "The prospective check confirms this: SARIMA got the size of the 2025 season about right (observed 102,862 against a median of 119,745) but under-predicted 2026 by a factor of 2.3, while Prophet over-predicted both years.",
    "The prospective check confirms this: SARIMA got the size of the 2025 season about right (observed 102,862 against a median of 119,745) but under-predicted January–October 2026 by a factor of 2.3, while Prophet over-predicted both years. The prospective Bangladesh evaluation showed that acceptable peak-timing performance did not imply accurate forecasts of cumulative case burden.")
rep(116, "These analyses did not change the choice of SARIMA, but they show that its advantage lies in residual adequacy and robustness, not in accuracy. On the log scale Prophet's probabilistic forecasts of Bangladesh were better.",
    "These analyses did not change the choice of SARIMA, but they show that its advantage lies in residual adequacy and robustness, not in accuracy. On the log scale Prophet's probabilistic forecasts of Bangladesh were better. In the third revision the selection was repeated with countries weighted equally (unchanged) and the Diebold–Mariano tests were adjusted for multiple comparisons (9 of 90 remain significant): no model dominates.")
rep(117, "### A.7 Second revision (December 2026)", "### A.7 Second revision (December 2026)")
cells[117]["source"] = src(cells[117]).rstrip() + """

### A.8 Third revision (December 2026)
* **Peak claims (Sections 10.6, 10.9).** "Observed maximum to date", "confirmed peak" and "forecast peak month" are distinguished: 2025 within one month (October official, November news-reported); 2026 right-censored at October.
* **Weighting of the selection (Section 8.6).** Countries weighted equally, one resolution per country, without Nepal, stricter and no residual gate.
* **Multiple testing (Section 8.7).** Holm and Benjamini–Hochberg adjustment of the Diebold–Mariano p-values.
* **Source reconciliation (Section 10.11).** Month-by-month sources and the 2025 total from three sources.
* **Wording.** No model is called clearly superior; intervals are described as wide and not shown to be calibrated; climate analyses are labelled exploratory; 2027 values are conditional scenarios.
"""

# ---------- new sections ----------
new_86 = [md(rd(M + "h86.md")), code(rd(C + "c_weight.py")), md(rd(M + "i86.md")),
          md(rd(M + "h87.md")), code(rd(C + "c_dm_adjust.py")), md(rd(M + "i87.md"))]
new_1011 = [md(rd(M + "h1011.md")), code(rd(C + "c_recon.py")), md(rd(M + "i1011.md"))]
# key results: three more entries
rep(114, 'json.dump(key,', 'key["selection_weighting"] = weight_tab.to_dict("records")\nkey["dm_multiple_testing"] = dm_adj.to_dict("records")\nkey["total_2025_sources"] = tot25.to_dict("index")\njson.dump(key,')
cells[113:113] = new_1011          # after 10.10 (cell 112)
cells[71:71] = new_86              # after 8.5 interpretation (cell 70)
for c in cells:
    if c["cell_type"] == "code":
        c["outputs"] = []; c["execution_count"] = None
json.dump(nb, open(fn, "w"), indent=1, ensure_ascii=False)
print(len(cells))
