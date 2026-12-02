#METHOD - 1, fibi will user wish

'''
def fibi(num):
    start = 0
    end = 1
    
    print(f"{start} {end}",end = " ")   #THIS CAN BE OPTIONAL, IF NUM = 1 THEN THE O.+/P WILL BE 0,1. SO CHANGE IF YOU WANT

    for i in range(num-2):
        start, end = end, start + end
        print(end, end = " ")
    
if __name__ == '__main__':
    num = int(input("Enter number: "))
    fibi(num)
'''


#METHOD -2, from and till, user wish

'''
def fibi(start, end):
    start = start
    next_ = start + 1
    print(start)
    for i in range(start, end+1):
        start, next_ = next_, start + next_
        print(start)

if __name__ == "__main__":
    start, end = map(int,input('Number: ').split())
    fibi(start, end)
'''


#FIBI NUMBERS IN BETWEEN USER DEFINED NUMBERS
'''
def fibi(start, end):
    a, b = 0,1
    while  a <= end:
        if a >= start:
            print(a)
        a, b = b, a+b

if __name__ == "__main__":
    start, end = map(int,input('Number: ').split())
    fibi(start, end)
'''
