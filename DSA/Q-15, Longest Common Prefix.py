#Method-1, using only min and max func's, TC is O(n*m)
def prefixer(arr):            
    first = min(arr)            
    last = max(arr)
    i = 0

    while i < len(last) and i < len(first):
        if first[i] == last[i]:
           i += 1      #u can use (ans += first[i]) but this but takes little more space, as the string neverr changes you can just print till the common letter, like ":3"(i in the loop) prints spa
        else:
            break
    return first[:i]

arr = ["sparta", "spartans", "spartas", "sparta123"]
p = prefixer(arr)
print(p)


#METHOD-1, using sorted()
'''
def prefixer(array):
    arr = sorted(array)              #arr.sort() and sorted(arr) is not the best if TIME COMPLEXTY matters to you. Check method-2
    first = arr[0]
    last = arr[-1]
    ans = ""
    i = 0
    while i < len(last) and i < len(first):
        if first[i] == last[i]:
            ans += first[i]
            i += 1
        else:
            return ans
    return ans

    
array = ["sparta", "spartans", "spartas"]
p = prefixer(array)
print(p)
print("max: ",max(arr4))
'''
