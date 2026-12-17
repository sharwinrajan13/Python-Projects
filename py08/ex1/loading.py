import importlib
import sys
from types import ModuleType

PACKAGES = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
}


def check_dependencies() -> dict[str, ModuleType]:
    print("Checking dependencies:")
    found: dict[str, ModuleType] = {}
    for name, message in PACKAGES.items():
        try:
            module = importlib.import_module(name)
        except ImportError:
            print(f"[MISSING] {name} - not installed")
            continue
        version = getattr(module, "__version__", "unknown")
        print(f"[OK] {name} ({version}) - {message}")
        found[name] = module
    return found


def show_install_help() -> None:
    print("\nSome programs could not be loaded.")
    print("Install them with pip:")
    print("  pip install -r requirements.txt")
    print("  python3 loading.py")
    print("Or with Poetry:")
    print("  poetry install")
    print("  poetry run python loading.py")
    print("\npip installs into the current environment from a flat list;")
    print("Poetry creates its own environment and locks exact versions.")


def analyze(modules: dict[str, ModuleType]) -> None:
    np = modules["numpy"]
    pd = modules["pandas"]
    matplotlib = modules["matplotlib"]
    matplotlib.use("Agg")
    plt = importlib.import_module("matplotlib.pyplot")

    print("Analyzing Matrix data...")
    size = 1000
    rng = np.random.default_rng(42)
    data = pd.DataFrame({
        "signal": rng.normal(0, 1, size).cumsum(),
        "glitches": rng.poisson(3, size),
    })
    print(f"Processing {len(data)} data points...")
    data["trend"] = data["signal"].rolling(50).mean()
    print(f"Average glitches per tick: {data['glitches'].mean():.2f}")

    print("Generating visualization...")
    fig, axes = plt.subplots(2, 1, figsize=(10, 6))
    axes[0].plot(data["signal"], color="#2c7fb8", linewidth=0.8,
                 label="Signal")
    axes[0].plot(data["trend"], color="#f03b20", label="50-tick average")
    axes[0].set_title("Matrix signal over time")
    axes[0].legend()
    axes[1].hist(data["glitches"], bins=range(0, 12), color="#41ab5d",
                 rwidth=0.85)
    axes[1].set_title("Glitches per tick")
    fig.tight_layout()
    fig.savefig("matrix_analysis.png")
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    modules = check_dependencies()
    if len(modules) != len(PACKAGES):
        show_install_help()
        sys.exit(1)
    analyze(modules)


if __name__ == "__main__":
    main()
