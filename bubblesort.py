def sorting(arr):
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


arr = [48, 49, 34, 28, 42, 37, 45, 46]
sorting(arr)
print(arr)
