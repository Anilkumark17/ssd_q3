
from .bubble_sort import BubbleSort
from .selection_sort import SelectionSort
from .quick_sort import QuickSort
from .merge_sort import MergeSort


class SortFactory:
    

    def __init__(self):
        """Initialize the factory with available sorting algorithms."""
        self.algorithms = {
            "bubble": BubbleSort(),
            "selection": SelectionSort(),
            "quick": QuickSort(),
            "merge": MergeSort(),
        }

    def sort_data(self, algorithm_name, ascending, list_size, input_list):
        
        # --- Validate algorithm name ---
        if not isinstance(algorithm_name, str):
            raise ValueError("Algorithm name must be a string")

        algo_key = algorithm_name.lower()
        if algo_key not in self.algorithms:
            choices = ", ".join(self.algorithms.keys())
            raise ValueError(
                f"Unknown algorithm '{algorithm_name}'. Choose from: {choices}"
            )

        # --- Validate sorting order ---
        ascending = self._parse_order(ascending)

        # --- Validate input size and elements ---
        self._validate_size(list_size, input_list)
        self._validate_elements(input_list)

        # --- Perform sorting ---
        sorter = self.algorithms[algo_key]
        sorted_list = sorter.sort(input_list, ascending=ascending)

        # --- Return sorted output ---
        return sorted_list

    def _parse_order(self, ascending_value):
     
        if isinstance(ascending_value, bool):
            return ascending_value

        if isinstance(ascending_value, str):
            order_str = ascending_value.lower()
            if order_str == "ascending":
                return True
            if order_str == "descending":
                return False
            raise ValueError("Order must be 'ascending' or 'descending'")

        raise ValueError("Ascending must be a bool or 'ascending'/'descending' string")

    def _validate_size(self, list_size, input_list):
        if not isinstance(list_size, int):
            raise ValueError("Size must be an integer")
        if not isinstance(input_list, list):
            raise TypeError("Input data must be a list of integers")
        if list_size != len(input_list):
            raise ValueError(
                f"Size parameter ({list_size}) does not match list length ({len(input_list)})"
            )
        if list_size >= 2 * 10**5:
            raise ValueError("List size must be less than 2×10^5 elements")

    def _validate_elements(self, input_list):
        for num in input_list:
            if not isinstance(num, int):
                raise TypeError("All elements must be integers")
            if num < -2_147_483_648 or num > 2_147_483_647:
                raise ValueError(f"Integer {num} out of 32-bit signed INT range")


# ---------------- MAIN EXECUTION (reads input.txt) ----------------
if __name__ == "__main__":
    import os

    input_path = os.path.join(os.path.dirname(__file__), "..", ".", "input.txt")
    input_path = os.path.abspath(input_path)
    output_path = os.path.join(os.path.dirname(__file__), "..", "reports", "output.txt")
    output_path = os.path.abspath(output_path)

    if not os.path.exists(input_path):
        print(f"Input file not found at {input_path}")
    else:
        with open(input_path, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]

        # Expecting:
        # algorithm: quick
        # order: ascending
        # size: 6
        # list: 8 3 1 5 9 2
        params = {}
        for line in lines:
            if ":" in line:
                key, value = line.split(":", 1)
                params[key.strip().lower()] = value.strip()

        try:
            algo = params.get("algorithm", "")
            if not algo:
                raise ValueError("Algorithm name is required")

            order = params.get("order", "ascending")
            size_str = params.get("size")
            if not size_str:
                raise ValueError("Size parameter is required")
            try:
                size = int(size_str)
            except ValueError as exc:
                raise ValueError(f"Invalid size value: {size_str}") from exc

            nums_str = params.get("list", "")
            if not nums_str:
                raise ValueError("Input list is required")
            try:
                nums = [int(x) for x in nums_str.split()]
            except ValueError as e:
                raise ValueError(f"Invalid number in input list: {e}") from e

            factory = SortFactory()
            result = factory.sort_data(
                algorithm_name=algo,
                ascending=order,
                list_size=size,
                input_list=nums
            )

            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as out:
                out.write("Sorted Output: " + " ".join(map(str, result)) + "\n")

            print(f"✅ Sorting complete! Output written to:\n{output_path}")

        except (ValueError, TypeError) as e:
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as out:
                out.write(f"Error: {str(e)}\n")
            print(f"❌ Error occurred: {e}")
