#Method-1, not O(n)
'''
arr = [-1,-100,3,99]
move = 2
if move > len(arr):
    print("Invalid")
else:
    for i in range(move):
        popped_element = arr.pop(-1)
        arr.insert(0,popped_element)
print(arr)  
'''


#Method-2 not O(n)
'''
class Solution(object):
    def rotate(self, nums, k):
        for i in range(k):
            popped = nums.pop(-1)
            nums.insert(0,popped)
        return nums
nums = [-1,-100,3,99]
k  = 2
sols = Solution()
sols.rotate(nums, k)
'''


#METHOD-3, O(n)
class solution(object):
    def rotate(self, arr, k):
        n = len(arr)
        if k > n:   #YOU CAN ADD k%=n if k>n.
            print("Invalid")
            return False
        def reverse(left, right):
            while left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1
            
        reverse(0,n-1)
        reverse(0,k-1)
        reverse(k, n-1)
        
            
sols = solution()
arr = list(map(int, input("Enter numbers: "). split()))
k = int(input("Enter a number to rotate list: "))
sols. rotate(arr, k)
print(arr)






