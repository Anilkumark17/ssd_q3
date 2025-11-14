"""Sort caller module for executing different sorting algorithms."""


class SortCaller:
    """Handles calling and executing different sorting algorithms."""

    def call_bubble_sort(self, arr):
        """Call bubble sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list using bubble sort
        """
        from Sorting_Package.src.bubble_sort import BubbleSort
        return BubbleSort.sort(arr)

    def call_quick_sort(self, arr):
        """Call quick sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list using quick sort
        """
        from Sorting_Package.src.quick_sort import QuickSort
        return QuickSort.sort(arr)

    def call_merge_sort(self, arr):
        """Call merge sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list using merge sort
        """
        from Sorting_Package.src.merge_sort import MergeSort
        return MergeSort.sort(arr)

    def call_selection_sort(self, arr):
        """Call selection sort algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list using selection sort
        """
        from Sorting_Package.src.selection_sort import SelectionSort
        return SelectionSort.sort(arr)