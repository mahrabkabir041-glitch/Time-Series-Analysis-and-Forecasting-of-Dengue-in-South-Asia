# Make the notebook easier to read without changing any computation:
#  - a short front page (what, key results, how to read, clickable contents)
#  - long design / revision lists moved to an appendix at the end
#  - a plain-language "In short" box under every chapter heading
#  - "(added after review)" tags removed from headings (the revision history is in the appendix)
#  - code cells collapsed by default (JupyterLab / VS Code); outputs stay visible
import json, re
fn = "/home/user/work/final/dengue_south_asia_final_analysis.ipynb"
nb = json.load(open(fn)); cells = nb["cells"]
src = lambda c: "".join(c["source"])
md = lambda t: dict(cell_type="markdown", metadata={}, source=t)

old0 = src(cells[0])
design = old0[old0.index("### 0.1 Research objectives"):]
design = design.replace("### 0.", "### A.")

anchors = {}
def anchor(title):
    return title.replace(" ", "-")          # JupyterLab / nbconvert heading anchors

front = """# Dengue in South Asia, 2010–2025: time-series analysis and forecasting
**Bangladesh, India, Nepal and Sri Lanka, with a prospective check of the Bangladesh forecast to October 2026**

Mahrab Kabir · supervisor Dr. Tahmina Akter · Institute of Applied Statistics and Data Science, University of Dhaka

---
### What this notebook does
1. Reads the OpenDengue national case counts (January 2010 – March 2025) and World Bank population.
2. Describes how large, how variable and how seasonal dengue is in each country.
3. Fits four forecasting models (ARIMA, SARIMA, Prophet, XGBoost) and two simple benchmarks to every series.
4. Chooses one model family using the **training data only**, then tests it.
5. Forecasts Bangladesh, and checks that forecast against official data published later (April 2025 – October 2026).

### Key results at a glance
| Question | Answer |
|---|---|
| Which model was selected? | **SARIMA(1,0,0)(0,1,1)₁₂**: the only model with white-noise residuals and a gain over the seasonal benchmark in all five seasonal series. Its accuracy advantage is small. |
| Does it forecast the **timing** of the season? | Yes, to within about 1–2 months. It placed the 2025 and 2026 peaks in October, as observed. |
| Does it forecast the **size** of the season? | No. 2025 was close to the forecast (102,862 cases vs a median of 119,745), but January–October 2026 was 2.3 times the forecast. |
| Are the prediction intervals honest? | Yes, every official month fell inside the 80% interval, but the intervals are very wide (a factor of about 100). |
| Updated outlook | About 190,000 cases in 2026; 2027 is given as two scenarios (SARIMA 142,000, Prophet 538,000). |

### How to read this notebook
* Every chapter starts with a short **In short** box in plain words. You can read only those boxes and the tables and figures.
* The code cells are **collapsed** (click the bar on the left of a cell to open one). Nothing has to be changed to run the notebook: *Run All* takes about 4 minutes.
* Every table is also saved as a CSV file in `outputs/tables` (numbered T01–T43), and every figure in `outputs/figures`.
* Terms: *training* = the first 80% of a series, used to fit the models; *test* = the last 20%, used only to check them; *PI* = prediction interval; *WIS* = weighted interval score (a score for the whole forecast distribution, lower is better).

### Contents
"""
toc = []
for c in cells:
    s = src(c)
    if c["cell_type"] == "markdown" and s.startswith("## "):
        t = s.split("\n")[0][3:].strip()
        toc.append(f"- [{t}](#{anchor(t)})")
toc.append("- [Appendix A. Study design (objectives, research questions, hypotheses) and revision history](#" + anchor("Appendix A. Study design (objectives, research questions, hypotheses) and revision history") + ")")
cells[0]["source"] = front + "\n".join(toc) + "\n"

SHORT = {
 "1.": "Loads the Python packages and fixes every setting (data folder, study window, 80/20 split, random seed) in one place.",
 "2.": "Reads the four OpenDengue files and the World Bank population file and joins them.",
 "3.": "Keeps national records inside January 2010 – March 2025, checks for duplicates and gaps, builds monthly, quarterly and annual series, and shows that the Bangladesh counts match the totals published by DGHS.",
 "4.": "Describes each country: incidence per 100,000, variability, trend and the share of cases in each month. Bangladesh and Nepal have one sharp August–October season; Sri Lanka has dengue all year.",
 "5.": "Looks at the series that are modelled: variance, seasonality and stationarity. These results decide how each series is transformed and differenced.",
 "6.": "Fits ARIMA, SARIMA, Prophet, XGBoost and two benchmarks to each of the seven series, with diagnostics for each model. Every series has its own short subsection.",
 "7.": "Collects the residual checks of all models in one table. Only SARIMA leaves uncorrelated residuals in every seasonal series.",
 "8.": "Compares the models and selects one family. The main selection (8.5) uses the training data only; SARIMA is selected.",
 "9.": "Checks whether the conclusions change under other choices: no weekly scaling, a drift term, possible reporting changes, a tuned Prophet and climate covariates.",
 "10.": "Builds the final Bangladesh model, tests it from six past origins, forecasts from March 2025, checks that forecast against official data to October 2026, and updates it. It forecasts the timing of the season well, but not its size.",
 "11.": "Summarises the answers to the research questions and lists which model assumptions hold.",
 "12.": "The conclusion in a few paragraphs.",
}
for c in cells:
    s = src(c)
    if c["cell_type"] == "markdown" and s.startswith("## "):
        num = s[3:].split(" ")[0]
        if num in SHORT:
            head, rest = (s.split("\n", 1) + [""])[:2]
            c["source"] = head + f"\n\n> **In short.** {SHORT[num]}\n\n" + rest.lstrip("\n")
    if c["cell_type"] == "markdown" and s.startswith("###"):
        h, rest = (src(c).split("\n", 1) + [""])[:2]
        h = re.sub(r" \((?:added after (?:the second )?review|revised design, second review)\)", "", h)
        c["source"] = h + ("\n" + rest if rest else "")
    if c["cell_type"] == "code":
        c["metadata"]["jupyter"] = {"source_hidden": True}
        c["metadata"]["collapsed"] = False
        c["metadata"]["tags"] = sorted(set(c["metadata"].get("tags", [])) | {"hide-input"})

cells.append(md("## Appendix A. Study design (objectives, research questions, hypotheses) and revision history\n\n" + design))
nb["cells"] = cells
json.dump(nb, open(fn, "w"), indent=1)
print(len(cells), "cells;", len(toc), "contents entries")
