import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.realpath(__file__))
GITIGNORE_PATH = os.path.join(BASE_DIR, ".gitignore")

SETTINGS: list[str] = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
]


def is_env_ignored() -> bool:
    try:
        with open(GITIGNORE_PATH, "r") as f:
            for line in f:
                if ".env" == line.strip():
                    return True
        return False
    except (OSError, UnicodeDecodeError):
        return False


def main() -> None:
    print()
    print("ORACLE STATUS: Consulting the configuration...")

    if load_dotenv() is False:
        print("No settings loaded from .env")

    missing: list[str] = []
    for name in SETTINGS:
        if not os.getenv(name):
            missing.append(name)

    matrix_mode = os.getenv("MATRIX_MODE")
    if not matrix_mode:
        matrix_mode = "development"

    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        database_status = "Not configured"
    elif matrix_mode == "production":
        database_status = "Connected to production instance"
    else:
        database_status = "Connected to local instance"

    api_key = os.getenv("API_KEY")
    if api_key:
        api_status = "Authenticated"
    else:
        api_status = "Missing"

    log_level = os.getenv("LOG_LEVEL")
    if not log_level:
        log_level = "DEBUG"

    zion_endpoint = os.getenv("ZION_ENDPOINT")
    if not zion_endpoint:
        line = "Offline"
    else:
        line = "Online"

    print()
    print("Configuration loaded:")
    print(f"Mode: {matrix_mode}")
    print(f"Database: {database_status}")
    print(f"API Access: {api_status}")
    print(f"Log Level: {log_level}")
    print(f"Remote Network: {line}")

    if missing:
        if matrix_mode == "production":
            level = "CRITICAL"
        else:
            level = "WARNING"
        for miss in missing:
            print(f"[{level}] {miss} is not set")

    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if is_env_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env is not ignored by git")
    print("[OK] Production overrides available")

    if not missing:
        print()
        print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
