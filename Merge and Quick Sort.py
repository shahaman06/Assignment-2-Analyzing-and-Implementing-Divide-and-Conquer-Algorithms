# -----------------------------------
# Merge Sort Implementation
# -----------------------------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# -----------------------------------
# Quick Sort Implementation
# -----------------------------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = []
    right = []

    for i in range(1, len(arr)):
        if arr[i] <= pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick_sort(left) + [pivot] + quick_sort(right)


# -----------------------------------
# Main Program
# -----------------------------------
import time

# Get input from user
user_input = input("Enter numbers separated by spaces: ")

# Convert input string to list of integers
numbers = list(map(int, user_input.split()))

print("\nOriginal List:")
print(numbers)

# Merge Sort Test
start = time.time()
merge_sorted = merge_sort(numbers.copy())
end = time.time()

print("\nMerge Sort Result:")
print(merge_sorted)
print("Merge Sort Time:", format(end - start, ".6f"), "seconds")

# Quick Sort Test
start = time.time()
quick_sorted = quick_sort(numbers.copy())
end = time.time()

print("\nQuick Sort Result:")
print(quick_sorted)
print("Quick Sort Time:", format(end - start, ".6f"), "seconds")