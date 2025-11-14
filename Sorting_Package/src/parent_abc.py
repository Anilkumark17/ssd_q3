

from abc import ABC, abstractmethod


class BaseSort(ABC):
   
    
    @abstractmethod
    def sort(self, data: list[int], ascending: bool = True) -> list[int]:
        """Sort the input list and return a new sorted list.
        
        All implementing classes must override this method to provide
        their specific sorting algorithm implementation.
        
        Args:
            data: List of integers to sort
            ascending: If True, sort in ascending order; otherwise descending
            
        Returns:
            list[int]: A new list containing the sorted elements. The original
                      list should not be modified.
        """
        pass