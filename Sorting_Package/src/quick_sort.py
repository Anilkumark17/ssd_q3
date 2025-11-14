"""Quick sort implementation module."""

from Sorting_Package.src.parent_abc import SortingAlgorithm


class QuickSort(SortingAlgorithm):
    """Implements the quick sort algorithm."""

    @staticmethod
    def sort(arr):
        """Sort array using quick sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list
        """
        if len(arr) <= 1:
            return arr
        pivot = arr[0]
        left = [x for x in arr[1:] if x <= pivot]
        right = [x for x in arr[1:] if x > pivot]
        return QuickSort.sort(left) + [pivot] + QuickSort.sort(right)

    def validate_input(self, arr):
        """Validate input before sorting.

        Args:
            arr: List to validate

        Returns:
            True if valid
        """
        return isinstance(arr, list)