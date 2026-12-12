import importlib


MODULES: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def main() -> None:
    missing: list[str] = []
    print()
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")
    for name, message in MODULES.items():
        try:
            module = importlib.import_module(name)
            print(f"[OK] {name} ({module.__version__}) - {message}")
        except ModuleNotFoundError:
            print(f"[MISSING]: {name}")
            missing.append(name)
    if missing:
        print("The required libraries are not installed.")
        print()
        print("Installation instructions:")
        print("Pip: cd ex0 && pip install -r requirements.txt")
        print("Poetry: cd ex0 && poetry install")
        return
    print()
    print("pip vs Poetry:")
    print(
        " requirements.txt declares what to install; "
        "pip resolves it at install time."
    )
    print(
        " pyproject.toml declares the same constraints, "
        "and Poetry pins the resolved"
    )
    print(" versions in poetry.lock so every install is identical.")
    print()
    print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
