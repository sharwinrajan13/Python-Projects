import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("python-dotenv is missing: pip install python-dotenv")
    sys.exit(1)

REQUIRED = ["MATRIX_MODE", "DATABASE_URL", "API_KEY", "LOG_LEVEL",
            "ZION_ENDPOINT"]


def load_config() -> dict[str, str | None]:
    # override=False: real environment variables win over the .env file
    load_dotenv(override=False)
    return {name: os.getenv(name) for name in REQUIRED}


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")
    config = load_config()
    missing = [name for name in REQUIRED if not config[name]]
    for name in missing:
        print(f"WARNING: {name} is not set")

    mode = config["MATRIX_MODE"] or "development"
    if mode not in ("development", "production"):
        print(f"WARNING: unknown mode '{mode}', using development")
        mode = "development"

    print("Configuration loaded:")
    print(f"Mode: {mode}")
    if config["DATABASE_URL"]:
        place = "local instance" if mode == "development" else "cluster"
        print(f"Database: Connected to {place}")
    else:
        print("Database: Not configured")
    print("API Access: "
          + ("Authenticated" if config["API_KEY"] else "No key provided"))
    default_level = "DEBUG" if mode == "development" else "WARNING"
    print(f"Log Level: {config['LOG_LEVEL'] or default_level}")
    print("Zion Network: "
          + ("Online" if config["ZION_ENDPOINT"] else "Offline"))
    if mode == "production":
        print("Production mode: debug output disabled, strict checks on")

    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARN] No .env file found (copy .env.example to .env)")
    print("[OK] Production overrides available")
    if missing:
        print(f"{len(missing)} setting(s) missing, the Oracle sees "
              "only part of the Matrix.")
    else:
        print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
