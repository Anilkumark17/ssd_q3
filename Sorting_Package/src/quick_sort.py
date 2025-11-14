

from .parent_abc import BaseSort


class QuickSort(BaseSort):

    
    def sort(self, data: list[int], ascending: bool = True) -> list[int]:
        """Sort the input list using quicksort algorithm.
        
        Args:
            data: List of integers to sort
            ascending: If True sort in ascending order, else descending
            
        Returns:
            list[int]: A new sorted list
        """
        if len(data) <= 1:
            return data.copy()  # Return copy to maintain consistency
            
        pivot = data[len(data) // 2]
        
        # Three-way partition (less, equal, greater)
        left = [x for x in data if (x < pivot if ascending else x > pivot)]
        middle = [x for x in data if x == pivot]
        right = [x for x in data if (x > pivot if ascending else x < pivot)]
        
        return self.sort(left, ascending) + middle + self.sort(right, ascending)
