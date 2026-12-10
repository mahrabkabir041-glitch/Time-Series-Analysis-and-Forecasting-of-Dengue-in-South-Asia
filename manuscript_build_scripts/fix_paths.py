# Make every input-file lookup robust and give a clear message when a file is missing.
import json
fn = "/home/user/work/final/dengue_south_asia_final_analysis.ipynb"
nb = json.load(open(fn)); cells = nb["cells"]
src = lambda c: "".join(c["source"])
def rep(i, old, new):
    s = src(cells[i]); assert old in s, (i, old[:50]); cells[i]["source"] = s.replace(old, new)

rep(4, '''DATA_DIR_CANDIDATES = [".", "..", "/mnt/project-files"]        # first folder that holds the data is used
DATA_DIR = next(d for d in DATA_DIR_CANDIDATES if glob.glob(os.path.join(d, "filtered_data_SEARO_*.csv")))
''', '''# Input files are looked for in these folders, in this order (relative to the folder the notebook runs in).
# Easiest layout: keep the notebook in the unzipped Zenodo folder, next to the data files and the
# official_data_2025_2026/ and climate_data/ folders.
SEARCH_DIRS = [".", "data", "..", "../data", "dengue-south-asia-timeseries", "/mnt/project-files"]

def find_input(pattern):
    """Return all files matching `pattern` (e.g. 'climate_data/x.csv') in the first search folder that has them."""
    for d in SEARCH_DIRS:
        hits = sorted(glob.glob(os.path.join(d, pattern)))
        if hits:
            return hits
    raise FileNotFoundError(
        f"Input file not found: {pattern}\\n"
        f"Searched in: {[os.path.abspath(d) for d in SEARCH_DIRS]}\\n"
        "Put the file (with its folder, if the name has one) next to this notebook, "
        "e.g. unzip the Zenodo archive and run the notebook from inside its folder.")

DATA_DIR = os.path.dirname(find_input("filtered_data_SEARO_*.csv")[0]) or "."   # folder with the OpenDengue extracts
''')
rep(4, 'print("Data folder:", os.path.abspath(DATA_DIR))', 'print("Data folder:", os.path.abspath(DATA_DIR))')
rep(6, 'files = sorted(glob.glob(os.path.join(DATA_DIR, DENGUE_GLOB)))', 'files = find_input(DENGUE_GLOB)')
s6 = src(cells[6]); i0 = s6.index("pop_file = "); i1 = s6.index("\n", i0)
cells[6]["source"] = s6[:i0] + "pop_file = find_input(POP_GLOB)[0]" + s6[i1:]
OFF = "official_data_2025_2026/Bangladesh_monthly_official_2025_2026.csv"
rep(14, '''OFF_FILE_C = next(p for p in [os.path.join(d, "official_data_2025_2026", "Bangladesh_monthly_official_2025_2026.csv") for d in [DATA_DIR, ".", ".."]]
                  if os.path.exists(p))''', f'OFF_FILE_C = find_input("{OFF}")[0]')
rep(90, '''CLIM_CANDIDATES = [os.path.join(d, "climate_data", "NASA_POWER_monthly_by_site_2010_2026.csv") for d in [DATA_DIR, ".", ".."]]
CLIM_FILE = next(p for p in CLIM_CANDIDATES if os.path.exists(p))''', 'CLIM_FILE = find_input("climate_data/NASA_POWER_monthly_by_site_2010_2026.csv")[0]')
rep(105, '''OFF_CANDIDATES = [os.path.join(d, "official_data_2025_2026", "Bangladesh_monthly_official_2025_2026.csv") for d in [DATA_DIR, ".", ".."]]
OFF_FILE = next(p for p in OFF_CANDIDATES if os.path.exists(p))''', f'OFF_FILE = find_input("{OFF}")[0]')
json.dump(nb, open(fn, "w"), indent=1, ensure_ascii=False); print("ok")
