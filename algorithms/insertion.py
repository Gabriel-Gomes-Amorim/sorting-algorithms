"""Insertion Sort implementation with counters for comparisons and swaps."""
def insertion_sort(arr):
    a = arr[:]
    n = len(a)
    comps = 0
    swaps = 0
    for i in range(1, n):
        chave = a[i]
        j = i - 1
        while j >= 0:
            comps += 1
            if a[j] > chave:
                a[j+1] = a[j]
                swaps += 1
                j -= 1
            else:
                break
        a[j+1] = chave
    return a, comps, swaps, 0
