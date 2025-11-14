from .parent_abc import BaseSort


class MergeSort(BaseSort):
    def sort(self, data: list[int], ascending: bool = True) -> list[int]:
        if len(data) <= 1:
            return data

        mid = len(data) // 2
        left = self.sort(data[:mid], ascending)
        right = self.sort(data[mid:], ascending)
        return self.merge(left, right, ascending)

    def merge(self, left: list[int], right: list[int], ascending: bool) -> list[int]:
        """Merge two sorted lists into a single sorted list.

        Args:
            left: First sorted list.
            right: Second sorted list.
            ascending: If True, produce ascending order; otherwise descending.

        Returns:
            A new list with elements from `left` and `right` merged in order.
        """
        result: list[int] = []
        i = j = 0
        while i < len(left) and j < len(right):
            if (ascending and left[i] <= right[j]) or (not ascending and left[i] >= right[j]):
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result
