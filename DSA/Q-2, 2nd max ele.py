def twomax(arr):
    maxi = float('-inf')
    maxi2 = float('-inf')
    for i in arr:
        if i > maxi:
            maxi2 = maxi
            maxi = i
        elif i > maxi2:
            maxi2 = i
    return maxi2

if __name__ == "__main__":
    arr = [1,2,3,4,5]
    print(twomax(arr))
