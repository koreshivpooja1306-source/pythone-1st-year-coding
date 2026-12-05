# Binary search program
def binary_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            low=mid+1
        elif arr[mid]>target:
            high=mid-1
    return-1

# input Area
print("Enter the sorted array in ascending order")
n=int(input("Enter the how many element are present: "))
arr = []
for i in range(n):
    num=int(input("Enter the numbers:"))
    arr.append(num)

target=int(input("Enter the number want to search:"))

result= binary_search(arr,target)

# Result show
if result!=-1:
    print("Elemnt Found",result+1)
else:
    print("Element not Found.")
        


