from .parent_abc import BaseSort
class BubbleSort(BaseSort):
    def sort(self, data: list[int], ascending: bool = True) -> list[int]:
        arr = data.copy()  
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if (ascending and arr[j] > arr[j + 1]) or (not ascending and arr[j] < arr[j + 1]):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr           
