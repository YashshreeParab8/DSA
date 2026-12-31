count=[0,0]
def quicksort(arr,low,high):
    if low<high:
        pivot=arr[low]
        i=low+1
        count[0]+=1
        for j in range(low+1,high+1):
            if arr[j]<pivot:
                arr[i],arr[j]=arr[j],arr[i]
                count[1]+=1
                i+=1
        arr[low],arr[i-1]=arr[i-1],arr[low]
        count[1]+=1
        quicksort(arr,low,i-2)
        quicksort(arr,i,high)

arr=[32,87,99,3,1,34]
n=len(arr)
quicksort(arr,0,n-1)
print(arr)