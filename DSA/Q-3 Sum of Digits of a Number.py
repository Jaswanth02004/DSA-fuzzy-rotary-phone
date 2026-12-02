def sumnum(num):
    summ = 0
    while num != 0:
        summ += num % 10
        num //= 10
    return summ



if __name__ == "__main__":
    num = abs(int(input("Enter number: "))) # 'abs' is MODULO, if not written -ve number input will make code run infinite
    print(sumnum(num))
