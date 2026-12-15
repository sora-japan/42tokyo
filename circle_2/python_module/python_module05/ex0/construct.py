import sys
import os
import site


def main() -> None:
    print()
    current_path = sys.prefix
    base_path = sys.base_prefix
    path = sys.executable
    global_packages = site.getsitepackages([base_path])[0]
    if current_path == base_path:
        print("LABORATORY STATUS: You are working in the open")
        print()
        print(f"Current Python: {path}")
        print("Virtual Environment: None detected")
        print()
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
        print()
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print(r"lab_env\Scripts\activate # On Windows")
        print()
        print("Then run this program again.")
    else:
        print("LABORATORY STATUS: The laboratory is sealed")
        print()
        print(f"Current Python: {path}")
        print(f"Virtual Environment: {os.path.basename(current_path)}")
        print(f"Environment Path: {current_path}")
        print()
        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.")
        print()
        print("Reagent installation path:")
        print(site.getsitepackages()[0])
        print()
        print("Global package path (not used here):")
        print(global_packages)


if __name__ == "__main__":
    main()
