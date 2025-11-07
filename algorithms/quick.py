"""Quick Sort implementation with random pivot and counters."""
import random
def quick_sort(arr):
    a = arr[:]
    comps = 0
    swaps = 0
    recursions = 0
    def partition(low, high):
        nonlocal comps, swaps, a
        pivot_idx = random.randint(low, high)
        a[pivot_idx], a[high] = a[high], a[pivot_idx]; swaps += 1
        pivot = a[high]
        i = low
        for j in range(low, high):
            comps += 1
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]; swaps += 1
                i += 1
        a[i], a[high] = a[high], a[i]; swaps += 1
        return i
    def _qs(low, high):
        nonlocal recursions
        if low >= high:
            return
        recursions += 1
        p = partition(low, high)
        if p-1 - low < high - (p+1):
            _qs(low, p-1); _qs(p+1, high)
        else:
            _qs(p+1, high); _qs(low, p-1)
    _qs(0, len(a)-1)
    return a, comps, swaps, recursions
