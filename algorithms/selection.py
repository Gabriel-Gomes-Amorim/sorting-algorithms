"""Selection Sort implementation with counters for comparisons and swaps."""
def selection_sort(arr):
    a = arr[:]
    n = len(a)
    comps = 0
    swaps = 0
    for i in range(n-1):
        min_idx = i
        for j in range(i+1, n):
            comps += 1
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            swaps += 1
    return a, comps, swaps, 0
