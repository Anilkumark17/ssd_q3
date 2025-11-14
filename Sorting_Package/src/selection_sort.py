
from .parent_abc import BaseSort


class SelectionSort(BaseSort):
  

    def sort(self, data: list[int], ascending: bool = True) -> list[int]:
        """Sort the input list using selection sort algorithm.
        
        Args:
            data: List of integers to sort
            ascending: If True sort in ascending order, else descending
            
        Returns:
            list[int]: A new sorted list, input remains unmodified
        """
        arr = data.copy()
        n = len(arr)
        
        for i in range(n):
            # Find min/max element in unsorted portion
            ext_index = i
            for j in range(i + 1, n):
                # Compare based on sort order
                if ((ascending and arr[j] < arr[ext_index]) or 
                    (not ascending and arr[j] > arr[ext_index])):
                    ext_index = j
            # Swap with first unsorted position
            arr[i], arr[ext_index] = arr[ext_index], arr[i]
            
        return arr
