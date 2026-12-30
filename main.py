
import os
import subprocess
import sys

def run_module(filename):
    print(f"\n{'=' * 50}")
    print(f"RUNNING: {filename}")
    print('=' * 50)

    result = subprocess.run(
        [sys.executable, filename],
        check=False
    )

    if result.returncode != 0:
        print(f"Error while running {filename}")
        return False

    return True


def main():
    print("\n========================================")
    print("   PYTHON DATA ANALYSIS APPLICATION")
    print("========================================")

    modules = [
        "data_analysis.py",
        "data_cleaning.py",
        "visualization.py",
        "api_integration.py",
        "report_generator.py"
    ]

    for module in modules:
        if not os.path.exists(module):
            print(f"\nFile not found: {module}")
            return

        if not run_module(module):
            print("\nApplication stopped due to an error.")
            return

    print("\n========================================")
    print("   APPLICATION COMPLETED SUCCESSFULLY!")
    print("========================================")


if __name__ == "__main__":
    main()
