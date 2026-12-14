#METHO-1
'''
from collections import Counter as count
arr = [1,2,3,4,5,5,6,1]
count_itemes = count(arr)
print(count_itemes)
'''


#METHOD - 2
'''
arr = [1,2,3,4,4,3,4,2,5]
arr_2 = ["a","b","c", "a"]
count = {}
count_2 = {}

for item in arr:
    if item in count:
        count[item] +=1
    else:
        count[item] = 1
print(count)

for item in arr_2:
    if item in count_2:
        count_2[item] +=1
    else:
        count_2[item] = 1
print(count_2)
'''
