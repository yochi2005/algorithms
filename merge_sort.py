def merge(a, b):
    # a and b are already sorted; c is the output array
    c = []
    i = 0  # walks through a
    j = 0  # walks through b

    # Copy the smaller front element into c, one at a time
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            c.append(a[i])
            i += 1
        else:
            c.append(b[j])
            j += 1

    # One list ran out: copy everything left from the other one
    c.extend(a[i:])
    c.extend(b[j:])
    return c


def merge_sort(arr):
    # BASE CASE: 0 or 1 elements is already sorted
    if len(arr) <= 1:
        return arr

    # Split in half (odd length is fine: e.g. 9 -> 4 and 5)
    mid = len(arr) // 2

    # 2 RECURSIVE CALLS
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Combine the two sorted halves
    return merge(left, right)


print(merge_sort([5, 4, 1, 8, 7, 2, 6, 3]))  # [1, 2, 3, 4, 5, 6, 7, 8]
print(merge_sort([3, 1, 2]))                 # [1, 2, 3]


# ------------------------------------------------------------
# Running time (from the lecture)
#   merge of M elements:   at most 6M operations
#   levels in the tree:    log2(n) + 1
#   cost per level:        2^j * 6 * (n / 2^j) = 6n
#   Merge Sort total:      T(n) = 6n*log2(n) + 6n
#   Big-O: T(n) <= 12 * n*log2(n) for all n >= 2  ->  O(n log n)
#
# Bubble Sort vs Merge Sort (growth, not exact units:
# Bubble counts comparisons, Merge counts lines of code)
#
#   n           Bubble: n(n-1)/2        Merge: 6n*log2(n) + 6n
#   8           28                      192
#   1,024       523,776                 67,584
#   1,000,000   ~500,000,000,000        ~125,600,000
# ------------------------------------------------------------
