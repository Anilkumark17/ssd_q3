"""Merge sort implementation module."""

from Sorting_Package.src.parent_abc import SortingAlgorithm


class MergeSort(SortingAlgorithm):
    """Implements the merge sort algorithm."""

    @staticmethod
    def sort(arr):
        """Sort array using merge sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list
        """
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = MergeSort.sort(arr[:mid])
        right = MergeSort.sort(arr[mid:])
        return MergeSort._merge(left, right)

    @staticmethod
    def _merge(left, right):
        """Merge two sorted arrays.

        Args:
            left: First sorted array
            right: Second sorted array

        Returns:
            Merged sorted array
        """
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def validate_input(self, arr):
        """Validate input before sorting.

        Args:
            arr: List to validate

        Returns:
            True if valid
        """
        return isinstance(arr, list)