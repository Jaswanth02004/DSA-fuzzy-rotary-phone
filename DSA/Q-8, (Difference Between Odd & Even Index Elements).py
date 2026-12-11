#METHOD - 1
'''
arr = [1,2,3,4,5,6,7]
even = 0
odd = 0
for i in range(0, len(arr), 2):
    print(i)
    even += arr[i]
for i in range(1, len(arr), 2):
    print(i)
    odd += arr[i]
print(even)
print(odd)
'''


#METHOD - 2

'''
arr = [int(x) for x in input("Enter Num: "). split()]
even = 0
odd = 0
for i in range(len(arr)):
    if i== 0:
        even += arr[i]
    elif i == 1:
        odd += arr[i]
    elif i%2 == 0:
        even += arr[i]
    else:
        odd += arr[i]

print(even)
print(odd)

"""  COMMENT-1
OR
arr = []
n = int(input("How many numbers? "))
for _ in range(n):
    arr.append(int(input("Enter num: ")))
print(arr)
"""

""" COMMENT-2
OR
arr = []
arr_in = list(map(int, input("Enter num: ").split()))
arr.extend(arr_in)  # Or simply: arr = arr_in
print(arr)
"""

'''


#METHOD - 3
'''
arr = [1,2,3,4,5,6,7]
even_sum = sum(arr[0::2])
odd_sum = sum(arr[1::2])
print(even_sum)
print(odd_sum)
'''
