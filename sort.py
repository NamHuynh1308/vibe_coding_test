def merge_sort(items):
    """Return a new list with the items sorted in ascending order using merge sort."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def quick_sort(arr):
    """Return a new list with the items sorted in ascending order using quick sort.

    Pick a pivot, split the items into smaller / equal / larger groups,
    then sort the smaller and larger groups the same way.

    Example: [3, 6, 1, 8, 2, 9, 2] with pivot 8
        -> sort([3, 6, 1, 2, 2]) + [8] + sort([9])
        -> [1, 2, 2, 3, 6, 8, 9]
    """
    # Base case: 0 or 1 items is already sorted
    if len(arr) <= 1:  # nothing left to split
        return list(arr)  # return a copy, not the original

    # Middle item as pivot avoids the worst case on already-sorted input
    pivot = arr[len(arr) // 2]  # value at the middle index

    # Partition into three groups
    smaller, equal, larger = [], [], []  # empty buckets to fill
    for item in arr:  # look at every item once
        if item < pivot:  # less than the pivot?
            smaller.append(item)  # goes on the left
        elif item == pivot:  # same as the pivot?
            equal.append(item)  # keeps duplicates together
        else:  # must be greater than the pivot
            larger.append(item)  # goes on the right

    # Sort each side, then join around the pivot
    return quick_sort(smaller) + equal + quick_sort(larger)  # left + middle + right
