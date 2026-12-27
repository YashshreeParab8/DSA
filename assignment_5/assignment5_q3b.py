# 3. Write a program to accept array elements from user and perform following
# operations
# a. Create Bubble_Sort Function to sort given array
# b. Create Binary_Search Function to search any elements in the data set
def Bubble_Sort(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:            
            break


def Binary_Search(arr, key):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1


n = int(input("Enter number of elements: "))
arr = [int(input(f"Element {i + 1}: ")) for i in range(n)]

Bubble_Sort(arr)                   # binary search needs sorted data
print("Sorted array:", arr)

key = int(input("Enter element to search: "))
pos = Binary_Search(arr, key)
if pos != -1:
    print(f"{key} found at position {pos + 1} of the sorted array")
else:
    print(f"{key} not found")