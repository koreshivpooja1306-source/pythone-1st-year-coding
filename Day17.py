# Linear search Python code
def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            return i # if element found then give position of that element
    return-1 # for loop complete but element not found then return -1

# take element from user
print("Enter the array of number wants to search.")
arr = list(map(int,input("Enter the numbers with space:").split()))

# take search element from user
target=int(input("Enter the to search:"))

# result function for return value define in function
result=linear_search(arr,target)

# print the result
if result!=-1:
    print("number found at",result+1)
else:
    print("number not found")