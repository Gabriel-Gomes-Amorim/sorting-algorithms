"""Shell Sort implementation with counters."""
def shell_sort(arr):
    a = arr[:]
    n = len(a)
    comps = 0
    swaps = 0
    gap = 1
    while gap < n/3:
        gap = 3*gap + 1
    while gap >= 1:
        for i in range(gap, n):
            temp = a[i]
            j = i
            while j >= gap:
                comps += 1
                if a[j-gap] > temp:
                    a[j] = a[j-gap]; swaps += 1
                    j -= gap
                else:
                    break
            a[j] = temp
        gap = gap // 3
    return a, comps, swaps, 0
