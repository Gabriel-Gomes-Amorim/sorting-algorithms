"""Bubble Sort implementation with counters for comparisons and swaps."""
def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    comps = 0
    swaps = 0
    for i in range(n-1):
        trocou = False
        for j in range(n-1-i):
            comps += 1
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                swaps += 1
                trocou = True
        if not trocou:
            break
    return a, comps, swaps, 0
