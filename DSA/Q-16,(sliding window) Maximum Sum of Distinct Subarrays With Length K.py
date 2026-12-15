'''
def two_sum(arr, k):
    first = 0
    last = k
    sum_list = []
    summ = 0
    limit = 0

    if len(arr)<k or k == 0:
        return "Invalid Array/K"
    else:
        seen = set()

        for item in arr:
            seen.add(item)
        seen_list = list(seen)
        print(seen_list)

        if len(seen) < k:
            return "Invalid Array/K"
        else:
            while last < len(seen_list)+1:   
                for i in range(first, last):
                        summ += seen_list[i]
                sum_list.append(summ)
                summ = 0
                limit += 1
                first += 1
                last += 1

    return f"{sum_list}"

if __name__ == "__main__":
    arr = [1,5,4,2,9,9,9]
    k = 3
    print(two_sum(arr,k))
'''



def two_sum(arr, k):
    first = 0
    last = k
    sum_list = []
    summ = 0
    limit = 0

    if len(arr)<k or k == 0:
        return 0
    else:
        seen = list()

        for item in arr:
            if item not in seen:
                seen.append(item)

        if len(seen) < k:
            return 0
        else:
            while last < len(seen)+1:   
                for i in range(first, last):
                        summ += seen[i]
                sum_list.append(summ)
                summ = 0
                limit += 1
                first += 1
                last += 1
    maxi = max(sum_list)
    return maxi

if __name__ == "__main__":
    arr = list(map(int, input("Enter Nums: ").split()))
    k = 3
    print(two_sum(arr,k))






















