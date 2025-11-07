"""Merge Sort implementation with counters for comparisons, movements and recursions."""
def merge_sort(arr):
    comps = 0
    moves = 0
    recursions = 0
    def merge(left, right):
        nonlocal comps, moves
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            comps += 1
            if left[i] <= right[j]:
                result.append(left[i]); i += 1
            else:
                result.append(right[j]); j += 1
                moves += 1
        if i < len(left):
            result.extend(left[i:])
        if j < len(right):
            result.extend(right[j:])
        return result
    def _ms(a):
        nonlocal recursions
        recursions += 1
        if len(a) <= 1:
            return a
        mid = len(a)//2
        left = _ms(a[:mid])
        right = _ms(a[mid:])
        return merge(left, right)
    sorted_arr = _ms(arr[:])
    return sorted_arr, comps, moves, max(recursions-1, 0)
