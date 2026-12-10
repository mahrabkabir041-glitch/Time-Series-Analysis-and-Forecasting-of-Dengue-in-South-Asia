# Vancouver (numbered, order of first citation) references and in-text citation conversion.
# In the content, citations are written author-year, e.g. "(Bhatt et al., 2013)" or "Bhatt et al. (2013)";
# convert(blocks...) replaces them with [n] numbers and returns the ordered reference list.
import re

# key: (author form with '&', year, Vancouver reference)
REFS = {
 "akaike": ("Akaike", "1974", "Akaike H. A new look at the statistical model identification. IEEE Trans Automat Contr. 1974;19(6):716–23. doi:10.1109/TAC.1974.1100705"),
 "bhatt": ("Bhatt et al.", "2013", "Bhatt S, Gething PW, Brady OJ, Messina JP, Farlow AW, Moyes CL, et al. The global distribution and burden of dengue. Nature. 2013;496(7446):504–7. doi:10.1038/nature12060"),
 "boxcox": ("Box & Cox", "1964", "Box GEP, Cox DR. An analysis of transformations. J R Stat Soc Series B Stat Methodol. 1964;26(2):211–52. doi:10.1111/j.2517-6161.1964.tb00553.x"),
 "boxjenkins": ("Box et al.", "2015", "Box GEP, Jenkins GM, Reinsel GC, Ljung GM. Time series analysis: forecasting and control. 5th ed. Hoboken (NJ): Wiley; 2015."),
 "chen": ("Chen & Guestrin", "2016", "Chen T, Guestrin C. XGBoost: a scalable tree boosting system. In: Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. New York: ACM; 2016. p. 785–94. doi:10.1145/2939672.2939785"),
 "opendengue": ("Clarke et al.", "n.d.", "Clarke J, Lim A, Gupte P, Pigott DM, van Panhuis WG, Brady OJ. OpenDengue: data from the OpenDengue database [dataset]. figshare [cited 2026 Oct 17]. doi:10.6084/m9.figshare.24259573"),
 "clarke": ("Clarke et al.", "2024", "Clarke J, Lim A, Gupte P, Pigott DM, van Panhuis WG, Brady OJ. A global dataset of publicly available dengue case count data. Sci Data. 2024;11:296. doi:10.1038/s41597-024-03120-7"),
 "cleveland": ("Cleveland et al.", "1990", "Cleveland RB, Cleveland WS, McRae JE, Terpenning I. STL: a seasonal-trend decomposition procedure based on loess. J Off Stat. 1990;6(1):3–73."),
 "dhimal": ("Dhimal et al.", "2015", "Dhimal M, Gautam I, Joshi HD, O'Hara RB, Ahrens B, Kuch U. Risk factors for the presence of chikungunya and dengue vectors (Aedes aegypti and Aedes albopictus), their altitudinal distribution and climatic determinants of their abundance in central Nepal. PLoS Negl Trop Dis. 2015;9(3):e0003545. doi:10.1371/journal.pntd.0003545"),
 "dickey": ("Dickey & Fuller", "1979", "Dickey DA, Fuller WA. Distribution of the estimators for autoregressive time series with a unit root. J Am Stat Assoc. 1979;74(366):427–31. doi:10.1080/01621459.1979.10482531"),
 "diebold": ("Diebold & Mariano", "1995", "Diebold FX, Mariano RS. Comparing predictive accuracy. J Bus Econ Stat. 1995;13(3):253–63. doi:10.1080/07350015.1995.10524599"),
 "earnest": ("Earnest et al.", "2012", "Earnest A, Tan SB, Wilder-Smith A, Machin D. Comparing statistical models to predict dengue fever notifications. Comput Math Methods Med. 2012;2012:758674. doi:10.1155/2012/758674"),
 "ebi": ("Ebi & Nealon", "2016", "Ebi KL, Nealon J. Dengue in a changing climate. Environ Res. 2016;151:115–23. doi:10.1016/j.envres.2016.07.026"),
 "engle": ("Engle", "1982", "Engle RF. Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. Econometrica. 1982;50(4):987–1007. doi:10.2307/1912773"),
 "friedman": ("Friedman", "1937", "Friedman M. The use of ranks to avoid the assumption of normality implicit in the analysis of variance. J Am Stat Assoc. 1937;32(200):675–701. doi:10.1080/01621459.1937.10503522"),
 "gharbi": ("Gharbi et al.", "2011", "Gharbi M, Quenel P, Gustave J, Cassadou S, La Ruche G, Girdary L, et al. Time series analysis of dengue incidence in Guadeloupe, French West Indies: forecasting models using climate variables as predictors. BMC Infect Dis. 2011;11:166. doi:10.1186/1471-2334-11-166"),
 "harvey89": ("Harvey", "1989", "Harvey AC. Forecasting, structural time series models and the Kalman filter. Cambridge: Cambridge University Press; 1989."),
 "hln": ("Harvey et al.", "1997", "Harvey D, Leybourne S, Newbold P. Testing the equality of prediction mean squared errors. Int J Forecast. 1997;13(2):281–91. doi:10.1016/S0169-2070(96)00719-4"),
 "hii": ("Hii et al.", "2012", "Hii YL, Zhu H, Ng N, Ng LC, Rocklöv J. Forecast of dengue incidence using temperature and rainfall. PLoS Negl Trop Dis. 2012;6(11):e1908. doi:10.1371/journal.pntd.0001908"),
 "hsan": ("Hsan et al.", "2019", "Hsan K, Hossain MM, Sarwar MS, Wilder-Smith A, Gozal D. Unprecedented rise in dengue outbreaks in Bangladesh. Lancet Infect Dis. 2019;19(12):1287."),
 "hurvich": ("Hurvich & Tsai", "1989", "Hurvich CM, Tsai CL. Regression and time series model selection in small samples. Biometrika. 1989;76(2):297–307. doi:10.1093/biomet/76.2.297"),
 "fpp3": ("Hyndman & Athanasopoulos", "2021", "Hyndman RJ, Athanasopoulos G. Forecasting: principles and practice. 3rd ed. Melbourne: OTexts; 2021. Available from: https://otexts.com/fpp3/"),
 "hyndkoe": ("Hyndman & Koehler", "2006", "Hyndman RJ, Koehler AB. Another look at measures of forecast accuracy. Int J Forecast. 2006;22(4):679–88. doi:10.1016/j.ijforecast.2006.03.001"),
 "iglewicz": ("Iglewicz & Hoaglin", "1993", "Iglewicz B, Hoaglin DC. How to detect and handle outliers. Milwaukee (WI): ASQC Quality Press; 1993."),
 "jarque": ("Jarque & Bera", "1987", "Jarque CM, Bera AK. A test for normality of observations and regression residuals. Int Stat Rev. 1987;55(2):163–72. doi:10.2307/1403192"),
 "johansson": ("Johansson et al.", "2019", "Johansson MA, Apfeldorf KM, Dobson S, Devita J, Buczak AL, Baugher B, et al. An open challenge to advance probabilistic forecasting for dengue epidemics. Proc Natl Acad Sci U S A. 2019;116(48):24268–74. doi:10.1073/pnas.1909865116"),
 "kruskal": ("Kruskal & Wallis", "1952", "Kruskal WH, Wallis WA. Use of ranks in one-criterion variance analysis. J Am Stat Assoc. 1952;47(260):583–621. doi:10.1080/01621459.1952.10483441"),
 "kpss": ("Kwiatkowski et al.", "1992", "Kwiatkowski D, Phillips PCB, Schmidt P, Shin Y. Testing the null hypothesis of stationarity against the alternative of a unit root: how sure are we that economic time series have a unit root? J Econom. 1992;54(1–3):159–78. doi:10.1016/0304-4076(92)90104-Y"),
 "ljung": ("Ljung & Box", "1978", "Ljung GM, Box GEP. On a measure of lack of fit in time series models. Biometrika. 1978;65(2):297–303. doi:10.1093/biomet/65.2.297"),
 "m4": ("Makridakis et al.", "2020", "Makridakis S, Spiliotis E, Assimakopoulos V. The M4 Competition: 100,000 time series and 61 forecasting methods. Int J Forecast. 2020;36(1):54–74. doi:10.1016/j.ijforecast.2019.04.014"),
 "martinez": ("Martinez & Silva", "2011", "Martinez EZ, Silva EAS. Predicting the number of cases of dengue infection in Ribeirão Preto, São Paulo State, Brazil, using a SARIMA model. Cad Saude Publica. 2011;27(9):1809–18. doi:10.1590/S0102-311X2011000900014"),
 "naher": ("Naher et al.", "2022", "Naher S, Rabbi F, Hossain MM, Banik R, Pervez S, Boitchi AB. Forecasting the incidence of dengue in Bangladesh: application of time series model. Health Sci Rep. 2022;5(4):e666. doi:10.1002/hsr2.666"),
 "schwarz": ("Schwarz", "1978", "Schwarz G. Estimating the dimension of a model. Ann Stat. 1978;6(2):461–4. doi:10.1214/aos/1176344136"),
 "seabold": ("Seabold & Perktold", "2010", "Seabold S, Perktold J. statsmodels: econometric and statistical modeling with Python. In: Proceedings of the 9th Python in Science Conference. 2010. p. 92–6. doi:10.25080/Majora-92bf1922-011"),
 "spearman": ("Spearman", "1904", "Spearman C. The proof and measurement of association between two things. Am J Psychol. 1904;15(1):72–101. doi:10.2307/1412159"),
 "tashman": ("Tashman", "2000", "Tashman LJ. Out-of-sample tests of forecasting accuracy: an analysis and review. Int J Forecast. 2000;16(4):437–50. doi:10.1016/S0169-2070(00)00065-0"),
 "taylor": ("Taylor & Letham", "2018", "Taylor SJ, Letham B. Forecasting at scale. Am Stat. 2018;72(1):37–45. doi:10.1080/00031305.2017.1380080"),
 "tissera": ("Tissera et al.", "2020", "Tissera HA, Jayamanne BDW, Raut R, Janaki SMD, Tozan Y, Samaraweera PC, et al. Severe dengue epidemic, Sri Lanka, 2017. Emerg Infect Dis. 2020;26(4):682–91. doi:10.3201/eid2604.190435"),
 "tukey": ("Tukey", "1977", "Tukey JW. Exploratory data analysis. Reading (MA): Addison-Wesley; 1977."),
 "wang": ("Wang et al.", "2006", "Wang X, Smith K, Hyndman R. Characteristic-based clustering for time series data. Data Min Knowl Discov. 2006;13(3):335–64. doi:10.1007/s10618-005-0039-x"),
 "withanage": ("Withanage et al.", "2018", "Withanage GP, Viswakula SD, Nilmini Silva Gunawardena YI, Hapugoda MD. A forecasting model for dengue incidence in the District of Gampaha, Sri Lanka. Parasit Vectors. 2018;11:262. doi:10.1186/s13071-018-2828-2"),
 "pollett": ("Pollett et al.", "2021", "Pollett S, Johansson MA, Reich NG, Brett-Major D, Del Valle SY, Venkatramanan S, et al. Recommended reporting items for epidemic forecasting and prediction research: the EPIFORGE 2020 guidelines. PLoS Med. 2021;18(10):e1003793. doi:10.1371/journal.pmed.1003793"),
 "worldbank": ("World Bank", "n.d.", "World Bank. Population, total (SP.POP.TOTL). World Development Indicators [dataset]. Washington (DC): World Bank; 2026 [updated 2026 Oct 8]. Available from: https://data.worldbank.org/indicator/SP.POP.TOTL"),
 "mannkendall": ("Mann", "1945", "Mann HB. Nonparametric tests against trend. Econometrica. 1945;13(3):245–59. doi:10.2307/1907187"),
 "hamedrao": ("Hamed & Rao", "1998", "Hamed KH, Rao AR. A modified Mann-Kendall trend test for autocorrelated data. J Hydrol. 1998;204(1–4):182–96. doi:10.1016/S0022-1694(97)00125-X"),
 "liboschik": ("Liboschik et al.", "2017", "Liboschik T, Fokianos K, Fried R. tscount: an R package for analysis of count time series following generalized linear models. J Stat Softw. 2017;82(5):1–51. doi:10.18637/jss.v082.i05"),
 "gelaro": ("Gelaro et al.", "2017", "Gelaro R, McCarty W, Suárez MJ, Todling R, Molod A, Takacs L, et al. The Modern-Era Retrospective Analysis for Research and Applications, version 2 (MERRA-2). J Clim. 2017;30(14):5419–54. doi:10.1175/JCLI-D-16-0758.1"),
 "nasapower": ("NASA Langley Research Center", "2026", "NASA Langley Research Center. Prediction Of Worldwide Energy Resources (POWER) Project: daily point data API, version 2 [Internet]. Hampton (VA): NASA Langley Research Center; 2026 [cited 2026 Dec 10]. Available from: https://power.larc.nasa.gov/"),
 "dghs0930": ("DGHS", "2026a", "Directorate General of Health Services (BD), Health Emergency Operation Center & Control Room. Daily dengue press release: 30 September 2026 [Internet]. Dhaka: DGHS; 2026 Sep 30 [cited 2026 Dec 10]. Available from: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-dghs/2026/9/eb331128-b2b1-4041-8a84-0b1ee97be8fc.pdf"),
 "dghs1031": ("DGHS", "2026b", "Directorate General of Health Services (BD), Health Emergency Operation Center & Control Room. Dengue press release: 31 October 2026 [Internet]. Dhaka: DGHS; 2026 Oct 31 [cited 2026 Dec 10]. Bengali. Available from: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-dghs/2026/9/0c49cad0-f42f-47e3-a460-0a6818d6590f.pdf"),
 "who2517": ("WHO SEARO", "2025a", "World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 17th (2025), 27 August 2025 [Internet]. New Delhi: WHO SEARO; 2025 Aug 27 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2025_17_searo_epi_bulletin.pdf"),
 "who2519": ("WHO SEARO", "2025b", "World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 19th (2025), 24 September 2025 [Internet]. New Delhi: WHO SEARO; 2025 Sep 24 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2025_19_searo_epi_bulletin.pdf"),
 "who2521": ("WHO SEARO", "2025c", "World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 21st (2025), 22 October 2025 [Internet]. New Delhi: WHO SEARO; 2025 Oct 22 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2025_21_searo_epi_bulletin.pdf"),
 "who2524": ("WHO SEARO", "2025d", "World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 24th (2025), 03 December 2025 [Internet]. New Delhi: WHO SEARO; 2025 Dec 3 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2025_24_searo_epi_bulletin.pdf"),
 "who2602": ("WHO SEARO", "2026", "World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 2nd (2026), 28 January 2026 [Internet]. New Delhi: WHO SEARO; 2026 Jan 28 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2026_02_searo_epi_bulletin.pdf"),
 "bdnews": ("bdnews24.com", "2025", "bdnews24.com. Bangladesh records highest monthly dengue fatalities in November this year [Internet]. Dhaka: bdnews24.com; 2025 Dec 1 [cited 2026 Dec 10]. Available from: https://bdnews24.com/bangladesh/988ee1fc1742"),
 "unb": ("United News of Bangladesh", "2025", "United News of Bangladesh. 19 dengue deaths, 5951 cases recorded in June alone [Internet]. Dhaka: UNB; 2025 Jul 1 [cited 2026 Dec 10]. Available from: https://unb.com.bd/category/Bangladesh/19-dengue-deaths-5951-cases-recorded-in-june-alone/163187"),
 "dailystar": ("Alam", "2025", "Alam H. A year of deadly dengue outbreak. The Daily Star [Internet]. 2025 Dec 31 [cited 2026 Dec 10]. Available from: https://www.thedailystar.net/news/bangladesh/news/year-deadly-dengue-outbreak-4070236"),
 "bracher": ("Bracher et al.", "2021", "Bracher J, Ray EL, Gneiting T, Reich NG. Evaluating epidemic forecasts in an interval format. PLoS Comput Biol. 2021;17(2):e1008618. doi:10.1371/journal.pcbi.1008618"),
 "gneiting": ("Gneiting & Raftery", "2007", "Gneiting T, Raftery AE. Strictly proper scoring rules, prediction, and estimation. J Am Stat Assoc. 2007;102(477):359–78. doi:10.1198/016214506000001437"),
 "hossain24": ("Hossain et al.", "2024", "Hossain K, Chowdhury S, Shanta IS, Hossain MS, Ghosh PK, Alam MS. Spatio-temporal patterns of dengue in Bangladesh during 2019 to 2023: implications for targeted control strategies. PLoS Negl Trop Dis. 2024;18(9):e0012503. doi:10.1371/journal.pntd.0012503"),
 "alamke": ("Alam et al.", "2025", "Alam KE, Ahmed MJ, Chalise R, Rahman MA, Mathin TT, Bhuiyan MIH, et al. Time series analysis of dengue incidence and its association with meteorological risk factors in Bangladesh. PLoS One. 2025;20(8):e0323238. doi:10.1371/journal.pone.0323238"),
 "rahman25": ("Rahman et al.", "2025", "Rahman MS, Amrin M, Shiddik MAB. Dengue early warning system and outbreak prediction tool in Bangladesh using interpretable tree-based machine learning model. Health Sci Rep. 2025;8(5):e70726. doi:10.1002/hsr2.70726"),
 "holm": ("Holm", "1979", "Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat. 1979;6(2):65–70."),
 "bh": ("Benjamini & Hochberg", "1995", "Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach to multiple testing. J R Stat Soc Series B Stat Methodol. 1995;57(1):289–300. doi:10.1111/j.2517-6161.1995.tb02031.x"),
 "shiddik": ("Shiddik et al.", "2026", "Shiddik MAB, Toshi FZ, Yesmin S, Rahman MS. District-level dengue early warning prediction system in Bangladesh using hybrid explainable AI and Bayesian deep learning. Trop Med Infect Dis. 2026;11(3):73. doi:10.3390/tropicalmed11030073"),
}

# longest author forms first so that 'Harvey et al.' is tried before 'Harvey'
_ORDER = sorted(REFS, key=lambda k: -len(REFS[k][0]))
_PAR = {f"{REFS[k][0]}, {REFS[k][1]}": k for k in REFS}           # "Bhatt et al., 2013"


def _tok(keys): return "⟦" + ",".join(keys) + "⟧"


def _mark(s):
    # narrative: "Bhatt et al. (2013)", "Martinez and Silva (2011)"
    for k in _ORDER:
        name, yr, _ = REFS[k]
        for nm in {name, name.replace(" & ", " and ")}:
            s = re.sub(re.escape(nm) + r" \(" + re.escape(yr) + r"\)", nm + " " + _tok([k]), s)
    # parenthetical groups
    def grp(m):
        parts = [p.strip() for p in m.group(1).split(";")]
        keys = [_PAR.get(p) for p in parts]
        if not any(keys): return m.group(0)
        rest = [p for p, k in zip(parts, keys) if not k]
        ks = [k for k in keys if k]
        return ("(" + "; ".join(rest) + ") " if rest else "") + _tok(ks)
    return re.sub(r"\(([^()]*)\)", grp, s)


def _walk(o, fn):
    if isinstance(o, str): return fn(o)
    if isinstance(o, list): return [_walk(x, fn) for x in o]
    if isinstance(o, dict): return {k: (_walk(v, fn) if k in ("text", "items", "title", "note", "rows", "header") else v) for k, v in o.items()}
    return o


def _fmt(nums):
    nums = sorted(set(nums)); out = []; i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1: j += 1
        out.append(f"{nums[i]}–{nums[j]}" if j - i >= 2 else ",".join(str(n) for n in nums[i:j + 1]))
        i = j + 1
    return "[" + ",".join(out) + "]"


def convert(*block_lists):
    """Replace author-year citations in the block lists (in document order); return (new lists, numbered refs)."""
    marked = [_walk(bl, _mark) for bl in block_lists]
    order = []
    def collect(s):
        for g in re.findall(r"⟦([^⟧]*)⟧", s):
            for k in g.split(","):
                if k not in order: order.append(k)
        return s
    for bl in marked: _walk(bl, collect)
    num = {k: i + 1 for i, k in enumerate(order)}
    out = [_walk(bl, lambda s: re.sub(r"⟦([^⟧]*)⟧", lambda m: _fmt([num[k] for k in m.group(1).split(",")]), s)) for bl in marked]
    left = []
    def check(s):
        left.extend(re.findall(r"[A-Z][A-Za-z'\-]+(?: et al\.)?(?: (?:&|and) [A-Z][A-Za-z'\-]+)?,? \(?(?:1[89]\d\d|20[0-2]\d|n\.d\.)\)?", s))
        return s
    for bl in out: _walk(bl, check)
    uncited = [k for k in REFS if k not in num]
    return out, [REFS[k][2] for k in order], left, uncited
