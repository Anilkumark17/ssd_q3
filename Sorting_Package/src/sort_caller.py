"""Sort caller module for executing different sorting algorithms."""

from Sorting_Package.src.bubble_sort import BubbleSort
from Sorting_Package.src.quick_sort import QuickSort
from Sorting_Package.src.merge_sort import MergeSort
from Sorting_Package.src.selection_sort import SelectionSort


class SortCaller:
    """Handles calling and executing different sorting algorithms."""

    def call_bubble_sort(self, arr):
        """Call bubble sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list using bubble sort
        """
        return BubbleSort.sort(arr)

    def call_quick_sort(self, arr):
        """Call quick sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list using quick sort
        """
        return QuickSort.sort(arr)

    def call_merge_sort(self, arr):
        """Call merge sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list using merge sort
        """
        return MergeSort.sort(arr)

    def call_selection_sort(self, arr):
        """Call selection sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list using selection sort
        """
        return SelectionSort.sort(arr)