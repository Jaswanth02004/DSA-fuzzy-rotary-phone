#Highest and lowest
'''
def minmax(arr):
    low = arr[0]
    high = arr[0]
    for i in arr:
        if i < low:
            low = i
        if i > high:
            high = i
    return low, high

    
if __name__ == "__main__":
    arr = [2,3,1,9,4,0,9]
    print(minmax(arr))
'''


# 1st & 2nd Highest and lowest
'''
def minmax(arr):
    
    low = low2 = float('inf')
    high = high2 = float('-inf')
    
    for i in arr:
        if i < low:
            low2 = low
            low = i
        elif i < low2:
            low2 = i
            
        if i > high:
            high2 = high
            high = i
        elif i > high2:
            high2 = i

    return "1st", low, high, "2nd", low2, high2

    
if __name__ == "__main__":
    arr = [0, 3, 1, 9, 4, 2]
    print(minmax(arr))
'''


#K-th Lowest & Highest
'''
import heapq
def minmax(arr, k):

    k_lowest = heapq.nsmallest(k, arr)[-1]  #THIS CREATES A LIST OF 'k' (3) SMALL ELEMENTS i.e., [1,2,3] & [-1] prints the last ele
    k_largest = heapq.nlargest(k, arr)[-1]  #THIS CREATES A LIST OF 'k' (3) LARGE ELEMENTS i.e., [9,8,7] & [-1] prints the last ele

    return f"{k}-lowest= {k_lowest}",f"{k}-Largest=  {k_largest}"

if __name__ == "__main__":
    k = 3
    arr = [1,2,3,4,5,6,7,8,9]
    print(minmax(arr,k))
'''
