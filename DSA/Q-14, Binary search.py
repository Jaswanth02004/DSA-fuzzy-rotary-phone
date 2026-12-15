#Method-1, Works only with sorted list

def binsearch(k, arr):
    low = 0
    high = len(arr)-1
    while low <= high:
            mid = low + (high - low) // 2
            if arr[mid] == k:
                return f"{k} is at index {mid}"
                
            elif k < arr[mid]:
                high = mid-1
            else:
                low = mid+1
    return False

arr = list(map(int,input().split()))
k = int(input())
result = binsearch(k, arr)
if result is False:
    print("No item found")
else:
    print(result)



#Method-2, with unsorted list, you can use SORTED() also.
'''
def bins(arr, k):
    for idx, val in enumerate(arr):
        if k == val:
            return f"{k} is at index {idx}"
    return False
arr = [9,8,7,4,6,5,1,3]
k = 9
result = bins(arr, k)
if result is False:
    print("No item found")
else:
    print(result)
'''
