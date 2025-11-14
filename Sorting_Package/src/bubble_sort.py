"""Bubble sort implementation module."""


class BubbleSort:
    """Implements the bubble sort algorithm."""

    @staticmethod
    def sort(arr):
        """Sort array using bubble sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list
        """
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr

    @staticmethod
    def validate_input(arr):
        """Validate input before sorting.

        Args:
            arr: List to validate

        Returns:
            True if valid
        """
        return isinstance(arr, list)