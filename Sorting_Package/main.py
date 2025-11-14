
import os
import sys

# Pylint error E0401 (import-error) is often caused when running main.py as a script.
# This block attempts to make the import work by adjusting the system path
# to include the package root, ensuring the first-party imports resolve correctly.
try:
    from Sorting_Package.src.sort_caller import SortFactory
except ImportError:
    # If main.py is run directly, its directory might need to be added.
    current_dir = os.path.dirname(os.path.abspath(__file__))
    package_root = os.path.dirname(current_dir)
    if package_root not in sys.path:
        sys.path.append(package_root)
    from src.sort_caller import SortFactory


def parse_input_file(filename: str = "input.txt") -> tuple[str, str, int, list[int]]:
    """
    Reads sorting parameters from a specified input file (e.g., input.txt).

    The file should contain key: value pairs for 'algorithm', 'order', 'size', and 'list'.

    Args:
        filename: The path to the input file. Defaults to "input.txt".

    Returns:
        A tuple containing (algorithm, order, size, data_list).
    """
    # W1514 Fix: Added encoding="utf-8"
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    params = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Using line.split(":", 1) safely handles lists that contain colons
        try:
            key, value = line.split(":", 1)
            params[key.strip().lower()] = value.strip()
        except ValueError:
            print(f"Warning: Skipping malformed line in input file: {line}")
            continue


    algorithm = params.get("algorithm", "quick")
    order = params.get("order", "ascending")
    size = int(params.get("size", "0"))
    data_list = list(map(int, params.get("list", "").split()))
    return algorithm, order, size, data_list


def main():
 
    print("📘 Sorting Demonstration using SortFactory\n")

    # Step 1: Parse input file
    base_dir = os.path.dirname(__file__)

    # W0612 Fix: Replaced unused variables 'algorithm' and 'order' with '_'
    _, _, size, data_list = parse_input_file(os.path.join(base_dir, "input.txt"))

    print(f"Original Data: {data_list}\n")

    # Step 2: Initialize SortFactory
    factory = SortFactory()

    # Step 3: Showcase all algorithms
    algorithms = ["bubble", "selection", "quick", "merge"]

    for algo in algorithms:
        # Ascending
        asc_sorted = factory.sort_data(algo, "ascending", size, data_list)
        # Descending
        desc_sorted = factory.sort_data(algo, "descending", size, data_list)

        print(f"🔹 Algorithm: {algo.capitalize()}")
        print(f"  Ascending : {asc_sorted}")
        print(f"  Descending: {desc_sorted}")
        print("-" * 40) # C0303 Fix: Removed trailing whitespace here

    print("\n✅ Demonstration complete!")


if __name__ == "__main__":
    main()
