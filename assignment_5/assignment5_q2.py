# 2. Write a program to accept array elements from user and write a quick sort
# function to sort the array elements
count = [0, 0]

def quick_sort(arr, low, high):

    if low < high:

        pivot = arr[low]
        i = low + 1

        count[0] += 1

        for j in range(low + 1, high + 1):

            if arr[j] < pivot:

                arr[i], arr[j] = arr[j], arr[i]
                count[1] += 1
                i += 1

        arr[low], arr[i - 1] = arr[i - 1], arr[low]
        count[1] += 1

        quick_sort(arr, low, i - 2)
        quick_sort(arr, i, high)


arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

quick_sort(arr, 0, n - 1)

print("Sorted array:", arr)
print("Total partitions:", count[0])
print("Total swaps:", count[1])