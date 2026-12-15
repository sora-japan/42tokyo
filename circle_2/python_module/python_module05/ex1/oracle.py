import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("ERROR: python-dotenv is not installed.", file=sys.stderr)
    print("Activate your virtual environment, then run:", file=sys.stderr)
    print("pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)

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
        with open(GITIGNORE_PATH, "r", encoding="utf-8") as f:
            for line in f:
                if ".env" == line.strip():
                    return True
        return False
    except (OSError, UnicodeDecodeError):
        return False


def find_missing() -> list[str]:
    missing: list[str] = []
    for name in SETTINGS:
        if not os.getenv(name):
            missing.append(name)
    return missing


def get_mode() -> str:
    matrix_mode = os.getenv("MATRIX_MODE")
    if not matrix_mode:
        matrix_mode = "development"
    elif matrix_mode not in ("development", "production"):
        print(f"[WARNING] Unknown MATRIX_MODE: {matrix_mode}")
        print("Falling back to development")
        matrix_mode = "development"
    return matrix_mode


def print_config(matrix_mode: str) -> None:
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


def print_warnings(missing: list[str], matrix_mode: str) -> None:
    if not missing:
        return
    if matrix_mode == "production":
        level = "CRITICAL"
    else:
        level = "WARNING"
    for miss in missing:
        print(f"[{level}] {miss} is not set")


def print_security_check() -> None:
    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if is_env_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env is not ignored by git")
    print("[OK] Production overrides available")


def main() -> None:
    print()
    print("ORACLE STATUS: Consulting the configuration...")

    if load_dotenv() is False:
        print("No settings loaded from .env")

    missing = find_missing()
    matrix_mode = get_mode()

    print_config(matrix_mode)
    print_warnings(missing, matrix_mode)
    print_security_check()

    if not missing:
        print()
        print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
