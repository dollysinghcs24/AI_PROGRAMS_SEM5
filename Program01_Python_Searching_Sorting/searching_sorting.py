# Program 1: Searching and sorting in Python (Lab 1)
# Dolly Singh - 1BF24CS106
#
# 1. Linear search            2. Bubble sort
# 3. Quick, merge and heap sort
# 4. Binary search (on the sorted list)


def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:  # already sorted, stop early
            break
    return a


def quick_sort(arr):
    if len(arr) <= 1:
        return arr[:]
    pivot = arr[len(arr) // 2]
    smaller = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    larger = [x for x in arr if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left, right = merge_sort(arr[:mid]), merge_sort(arr[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


def heapify(a, size, root):
    largest = root
    l, r = 2 * root + 1, 2 * root + 2
    if l < size and a[l] > a[largest]:
        largest = l
    if r < size and a[r] > a[largest]:
        largest = r
    if largest != root:
        a[root], a[largest] = a[largest], a[root]
        heapify(a, size, largest)


def heap_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):  # build a max heap
        heapify(a, n, i)
    for end in range(n - 1, 0, -1):  # move the max to the end, shrink the heap
        a[0], a[end] = a[end], a[0]
        heapify(a, end, 0)
    return a


if __name__ == "__main__":
    data = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
    key = int(input("Enter the element to search: "))

    pos = linear_search(data, key)
    print("\nLinear search :", f"found at index {pos}" if pos != -1 else "not found")

    print("Bubble sort   :", bubble_sort(data))
    print("Quick sort    :", quick_sort(data))
    print("Merge sort    :", merge_sort(data))
    print("Heap sort     :", heap_sort(data))

    sorted_data = merge_sort(data)
    pos = binary_search(sorted_data, key)
    print(
        "Binary search :",
        f"found at index {pos} of the sorted list" if pos != -1 else "not found",
    )
