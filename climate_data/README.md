# Monthly climate covariates, January 2010 to October 2026

`NASA_POWER_monthly_by_site_2010_2026.csv`: monthly total rainfall (mm), mean 2 m air temperature (°C) and mean 2 m relative humidity (%) at 17 sites, aggregated from daily values. The raw daily JSON responses are in `raw_nasa_power/`.

- **Source.** NASA Prediction Of Worldwide Energy Resources (POWER) daily point API, community AG, parameters PRECTOTCORR (bias-corrected precipitation), T2M and RH2M. POWER meteorology comes from the MERRA-2 reanalysis (about 0.5° × 0.625°). Downloaded 10 December 2026.
- **Why not ERA5.** ERA5 was the first choice. The free Open-Meteo ERA5 archive refused the request on 10 December 2026 ("daily API request limit exceeded"), so NASA POWER was used with the author's agreement. The notebook reads whichever file is present, so ERA5 data in the same layout can replace this file later.
- **Sites.** Bangladesh: the eight divisional headquarters (Dhaka, Chattogram, Khulna, Rajshahi, Barishal, Sylhet, Rangpur, Mymensingh). Sri Lanka: Colombo, Kandy, Galle, Jaffna, Batticaloa. Nepal: Kathmandu, Biratnagar, Pokhara, Nepalgunj. National values in the notebook are unweighted means across a country's sites.
- **Request used** (one per site): `https://power.larc.nasa.gov/api/temporal/daily/point?parameters=PRECTOTCORR,T2M,RH2M&community=AG&longitude=<lon>&latitude=<lat>&format=JSON&start=20100101&end=20261031`

## Reference (Vancouver)
NASA Langley Research Center. Prediction Of Worldwide Energy Resources (POWER) Project: daily point data API, version 2 [Internet]. Hampton (VA): NASA Langley Research Center; 2026 [cited 2026 Dec 10]. Available from: https://power.larc.nasa.gov/
