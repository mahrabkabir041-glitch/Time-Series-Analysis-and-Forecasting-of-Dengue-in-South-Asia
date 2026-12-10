# Bangladesh monthly dengue data from official sources, March 2025 to October 2026

_Note for this archive: the `sources/` folder of source PDFs is not included; every source is listed with its URL in the References below._

Compiled 10 December 2026. Data file: `Bangladesh_monthly_official_2025_2026.csv`.

## What the numbers are
- **Cases** are hospitalised (admitted) dengue cases reported to the DGHS Health Emergency Operation Center & Control Room. Bangladesh reports only hospitalised cases, which is the same definition as the OpenDengue series used in the project.
- **Months** follow DGHS report dates. Each daily release covers the 24 hours up to 8 AM on its date, and DGHS's own monthly chart adds up the releases dated within each calendar month.
- Nothing was interpolated or estimated. Every row says how reliable its source is in `status` (cases) and `deaths_status` (deaths):
  - `official_DGHS`: read directly from a DGHS press release.
  - `official_WHO_citing_DGHS`: monthly total stated in a WHO SEARO bulletin.
  - `official_WHO_via_OpenDengue`: the WHO-sourced record in the project's own OpenDengue file.
  - `secondary_news_citing_DGHS`: the DGHS figure as printed by Bangladeshi news outlets. **This is not an official document.** Replace it once the DGHS 2025 archive is back online.

## Coverage
| Month(s) | Cases | Deaths |
|---|---|---|
| Mar 2025 | 336, from OpenDengue (WHO record) [20] | 0 (news) |
| Apr, May, Jun 2025 | 701, 1,773, 5,951 (news) [16,17] | 7, 3, 19 (news) |
| Jul, Aug, Sep, Oct 2025 | WHO SEARO [5–8] | news [16,18] |
| Nov 2025 | 24,535 (news) [18,19] | 104 (news) |
| Dec 2025 | 8,465, WHO SEARO [9] | 31, provisional (derived from the news annual total) |
| Jan to Sep 2026 | DGHS press release of 30 Sep 2026 [1] | DGHS [1] |
| Oct 2026 | 55,380, DGHS [1,2]; WHO gives the same [15] | 174, DGHS [1,2] |

## Why the news-sourced 2025 values can be trusted (but should still be replaced)
- **They match the official figures wherever the two overlap.** The DGHS month-wise table quoted by bdnews24 on 1 Dec 2025 [16] gives exactly the WHO/OpenDengue values for Jan, Mar, Jul, Aug, Sep and Oct 2025.
- **Independent outlets agree.** UNB [17] gives the same May and June figures. RSS/Ratopati [18] and The Daily Star [19] give the same November figure.
- **The year adds up.** Jan to Dec 2025 sums to 102,862 cases, against 102,861 in The Daily Star's year-end total [19].
- **The Nov deaths check out.** bdnews24's table shows 99 Nov deaths, but its own year-to-date total (382) only works with 104, which is the figure RSS gives [18].

**Still to replace with official sources:** Apr to Jun and Nov 2025 cases, and all 2025 deaths. DGHS keeps its daily releases from 1 Jan 2025 to 3 Sep 2026 on dashboard.dghs.gov.bd, linked from [4], and that server showed "Server down for maintenance" on 10 Dec 2026. The release of 31 Dec 2025 should hold the official 2025 monthly charts for both cases and deaths.

**A WHO figure to avoid:** WHO SEARO bulletin 2026 no. 01 gives 2025 as "105 276 dengue cases and 2 440 dengue-related deaths" as of ISO week 52. The death figure is not credible, since DGHS reports about 412–413 deaths, and it should not be used.

## Prospective check against the SARIMA forecast (T31)
For every month from Apr 2025 to Oct 2026, the observed count falls inside both the 80% and the 95% prediction intervals. Except Aug and Sep 2025, the observed counts are above the SARIMA median: about 2 to 2.5 times higher from Jan to Aug 2026, 3.3 times in Sep 2026 and 3.8 times in Oct 2026. The 2026 season was larger than the model's median path. The columns `obs_over_sarima_median`, `within_80pct_PI` and `within_95pct_PI` in the CSV give these figures by month.

## References (Vancouver)
1. Directorate General of Health Services (BD), Health Emergency Operation Center & Control Room. Daily dengue press release: 30 September 2026 [Internet]. Dhaka: DGHS; 2026 Sep 30 [cited 2026 Dec 10]. Available from: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-dghs/2026/9/eb331128-b2b1-4041-8a84-0b1ee97be8fc.pdf
2. Directorate General of Health Services (BD), Health Emergency Operation Center & Control Room. Dengue press release: 31 October 2026 [Internet]. Dhaka: DGHS; 2026 Oct 31 [cited 2026 Dec 10]. Bengali. Available from: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-dghs/2026/9/0c49cad0-f42f-47e3-a460-0a6818d6590f.pdf
3. Directorate General of Health Services (BD). Dengue press releases, 4 September 2026 to date [Internet]. Dhaka: DGHS; 2026 [cited 2026 Dec 10]. Bengali. Available from: https://dghs.gov.bd/pages/miscellaneous-infos?filters=%7B%22miscellaneous_info_type%22%3A%226a9cf0471fa8cd87d1f50227%22%7D
4. Directorate General of Health Services (BD). Dengue press releases, up to 3 September 2026 [Internet]. Dhaka: DGHS; 2026 [cited 2026 Dec 10]. Bengali. Available from: https://dghs.gov.bd/pages/static-pages/dengue-press-release-gxrgtg-6a9eb4cc7a024513d1b8c896
5. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 17th (2025), 27 August 2025 [Internet]. New Delhi: WHO SEARO; 2025 Aug 27 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2025_17_searo_epi_bulletin.pdf
6. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 19th (2025), 24 September 2025 [Internet]. New Delhi: WHO SEARO; 2025 Sep 24 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2025_19_searo_epi_bulletin.pdf
7. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 21st (2025), 22 October 2025 [Internet]. New Delhi: WHO SEARO; 2025 Oct 22 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2025_21_searo_epi_bulletin.pdf
8. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 24th (2025), 03 December 2025 [Internet]. New Delhi: WHO SEARO; 2025 Dec 3 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2025_24_searo_epi_bulletin.pdf
9. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 2nd (2026), 28 January 2026 [Internet]. New Delhi: WHO SEARO; 2026 Jan 28 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2026_02_searo_epi_bulletin.pdf
10. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 7th (2026), 08 April 2026 [Internet]. New Delhi: WHO SEARO; 2026 Apr 8 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2026_07_searo_epi_bulletin.pdf
11. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 14th (2026), 15 July 2026 [Internet]. New Delhi: WHO SEARO; 2026 Jul 15 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2026_14_searo_epi_bulletin.pdf
12. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 17th (2026), 26 August 2026 [Internet]. New Delhi: WHO SEARO; 2026 Aug 26 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2026_17_searo_epi_bulletin.pdf
13. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 19th (2026), 23 September 2026 [Internet]. New Delhi: WHO SEARO; 2026 Sep 23 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2026_19_searo_epi_bulletin.pdf
14. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 21st (2026), 21 October 2026 [Internet]. New Delhi: WHO SEARO; 2026 Oct 21 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2026_21_searo_epi_bulletin.pdf
15. World Health Organization Regional Office for South-East Asia. Biweekly epidemiological bulletin, WHO Health Emergencies Programme: 24th (2026), 02 December 2026 [Internet]. New Delhi: WHO SEARO; 2026 Dec 2 [cited 2026 Dec 10]. Available from: https://cdn.who.int/media/docs/default-source/searo/whe/wherepib/2026_24_searo_epi_bulletin.pdf
16. bdnews24.com. Bangladesh records highest monthly dengue fatalities in November this year [Internet]. Dhaka: bdnews24.com; 2025 Dec 1 [cited 2026 Dec 10]. Available from: https://bdnews24.com/bangladesh/988ee1fc1742
17. United News of Bangladesh. 19 dengue deaths, 5951 cases recorded in June alone [Internet]. Dhaka: UNB; 2025 Jul 1 [cited 2026 Dec 10]. Available from: https://unb.com.bd/category/Bangladesh/19-dengue-deaths-5951-cases-recorded-in-june-alone/163187
18. Rastriya Samachar Samiti. Bangladesh reports 102,562 dengue cases, 412 deaths in 2025 [Internet]. Kathmandu: Ratopati; 2025 Dec 28 [cited 2026 Dec 10]. Available from: https://english.ratopati.com/story/44072/bangladesh-reports-102-562-dengue-cases-412-deaths-in-2025
19. Alam H. A year of deadly dengue outbreak. The Daily Star [Internet]. 2025 Dec 31 [cited 2026 Dec 10]. Available from: https://www.thedailystar.net/news/bangladesh/news/year-deadly-dengue-outbreak-4070236
20. Clarke J, Lim A, Gupte P, Pigott DM, van Panhuis WG, Brady OJ. OpenDengue: data from the OpenDengue database [dataset]. figshare [cited 2026 Oct 17]. doi:10.6084/m9.figshare.24259573
