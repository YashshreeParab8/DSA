def binarysearch(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<=key:
            low=mid+1
        else:
            high=mid-1
    print("element not found")

arr=[]
no=int(input("enter len"))
for i in range(no):
    num=int(input("enter sorted elements:"))
    arr.append(num)

key=int(input("enter element to search:"))
pos=binarysearch(arr,key)
if pos==-1:
    print("element not found")
else:
    print(f"element found at {pos+1}")