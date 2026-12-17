# py08 – The Matrix 💊

Real-world Python setup: virtual environments, dependencies (pip vs Poetry), and configuration with `.env` files. Exercise 1 is a small **data analysis and visualisation** with pandas, numpy and matplotlib.

---

### ex0 – `construct.py`
**Learns:** detecting a virtual environment.
```python
def in_virtual_env() -> bool:
    return sys.prefix != sys.base_prefix
```
**Try it:**
```bash
python3 ex0/construct.py                  # global: shows instructions
python3 -m venv matrix_env
source matrix_env/bin/activate
python3 ex0/construct.py                  # inside the venv
```
**Explain:** a venv keeps a project's packages separate, so projects can't break each other. Don't commit `matrix_env/` (it's in `.gitignore`).

### ex1 – `loading.py` 📊
**Learns:** checking dependencies safely, then analysing data and drawing a chart.
```python
module = importlib.import_module(name)     # ImportError if missing
...
data = pd.DataFrame({
    "signal": rng.normal(0, 1, size).cumsum(),   # numpy makes the data
    "glitches": rng.poisson(3, size),
})
data["trend"] = data["signal"].rolling(50).mean()  # 50-tick moving average
fig.savefig("matrix_analysis.png")
```
The chart shows the signal with its moving average, and a histogram of glitches.
**Run:**
```bash
pip install -r ex1/requirements.txt && python3 ex1/loading.py
# or
cd ex1 && poetry install && poetry run python loading.py
```
**Explain:** `requirements.txt` is a simple list for pip. `pyproject.toml` lets Poetry create its own environment and lock exact versions.

### ex2 – `oracle.py`
**Learns:** keeping settings and secrets out of the code.
```python
load_dotenv(override=False)      # real environment variables win over .env
config = {name: os.getenv(name) for name in REQUIRED}
```
**Run:**
```bash
cd ex2 && pip install python-dotenv
python3 oracle.py                                   # warnings: nothing set
cp .env.example .env && python3 oracle.py           # development
MATRIX_MODE=production python3 oracle.py            # override
```
**Explain:** `.env` holds real secrets, so it's in `.gitignore`. Only `.env.example` (fake values) is committed.
