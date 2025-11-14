"""Parent abstract base class for sorting algorithms."""

from abc import ABC, abstractmethod


class SortingAlgorithm(ABC):
    """Abstract base class defining the interface for sorting algorithms."""

    @abstractmethod
    def sort(self, arr):
        """Sort the array using the implemented algorithm.

        Args:
            arr: List of elements to sort

        Returns:
            Sorted list
        """

    def validate_input(self, arr):
        """Validate input array before sorting.

        Args:
            arr: List to validate

        Returns:
            True if valid, False otherwise
        """
        return isinstance(arr, list)