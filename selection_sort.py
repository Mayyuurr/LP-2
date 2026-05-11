def selection_sort(arr):
    """Greedily picks the minimum element from the unsorted part."""
    n = len(arr)
    temp_arr = arr[:]  # Work on a copy
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if temp_arr[j] < temp_arr[min_idx]:
                min_idx = j
        temp_arr[i], temp_arr[min_idx] = temp_arr[min_idx], temp_arr[i]
    return temp_arr

if __name__ == "__main__":
    # print("=== Greedy Selection Sort ===")
    # numbers = [29, 10, 14, 37, 13]
    # print(f"Original: {numbers}")
    # print(f"Sorted:   {selection_sort(numbers)}\n")

    num=int(input("Enter the number of elements: "))
    arr=[int(input(f"Enter element {i+1}: ")) for i in range(num)]

    print(f"Original: {arr}")
    print(f"Sorted:   {selection_sort(arr)}\n")
