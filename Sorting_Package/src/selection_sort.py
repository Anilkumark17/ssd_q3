"""Selection sort implementation module."""

from Sorting_Package.src.parent_abc import SortingAlgorithm


class SelectionSort(SortingAlgorithm):
    """Implements the selection sort algorithm."""

    @staticmethod
    def sort(arr):
        """Sort array using selection sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list
        """
        n = len(arr)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        return arr

    def validate_input(self, arr):
        """Validate input before sorting.

        Args:
            arr: List to validate

        Returns:
            True if valid
        """
        return isinstance(arr, list)