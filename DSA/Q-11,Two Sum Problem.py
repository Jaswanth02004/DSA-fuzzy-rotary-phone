#METHOD-1, O(n2) is the TC
'''
def twosum(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            a,b = arr[i],arr[j]
            if a+b == target or a-b == target or b-a == target:
                print("Target Fouond", a,b)
                return True

if __name__ == "__main__":
    arr = [1,2,3,-1,-2,-3]
    target = int(input("Enter num:"))
    if not (twosum(arr, target)):
        print("Target not Found")
'''

#METHOD-2, O(n)
def twosum(arr, target):
    seen = set()
    for a in arr:
        solutions = (target + a, a - target, target - a)
        for b in solutions:
            if b in seen:
                print("Match Found", a,b)
                return True
        seen.add(a)
    return False

if __name__ == "__main__":
    target = int(input("Enter Num: "))
    arr = [0,1,2,3,-1,2,-6,-7]
    if not twosum(arr, target):
        print("No Match Found")

