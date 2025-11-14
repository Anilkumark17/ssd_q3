"""Shell sort implementation module."""

from .parent_abc import SortingAlgorithm


class ShellSort(SortingAlgorithm):
    """Implements the shell sort algorithm."""

    @staticmethod
    def sort(arr):
        """Sort array using shell sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list
        """
        n = len(arr)
        gap = n // 2
        while gap > 0:
            for i in range(gap, n):
                temp = arr[i]
                j = i
                while j >= gap and arr[j - gap] > temp:
                    arr[j] = arr[j - gap]
                    j -= gap
                arr[j] = temp
            gap //= 2
        return arr

    def validate_input(self, arr):
        """Validate input before sorting.

        Args:
            arr: List to validate

        Returns:
            True if valid
        """
        return isinstance(arr, list)