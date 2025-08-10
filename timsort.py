def insertion_sort(arr, left, right):
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def merge(arr, l, m, r):
    left = arr[l:m+1]
    right = arr[m+1:r+1]
    i = j = 0
    k = l

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    arr[k:r+1] = left[i:] + right[j:]

def timsort(arr):
    n = len(arr)
    min_run = 4  # Giả định nhỏ cho ví dụ

    # 1. Sort từng đoạn nhỏ bằng insertion sort
    for start in range(0, n, min_run):
        end = min(start + min_run - 1, n - 1)
        insertion_sort(arr, start, end)
        print(f"Insertion sort [{start}:{end}] =>", arr)

    size = min_run
    # 2. Merge lại dần dần
    while size < n:
        for left in range(0, n, 2*size):
            mid = min(n - 1, left + size - 1)
            right = min(n - 1, left + 2*size - 1)

            if mid < right:
                merge(arr, left, mid, right)
                print(f"Merge [{left}:{mid}] and [{mid+1}:{right}] =>", arr)
        size *= 2

numbers = [3,4,5,6,7,6,7,6,87,9,88,98,9,0,2]

timsort(numbers)
print(numbers)