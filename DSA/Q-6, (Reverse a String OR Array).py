#USING BUILT-INs
'''
text = "i am jaswanth"
list_ = ["a",'s' ,'d','f','t','y','u']
print(text[::-1])
print(list_[::-1])
'''


#Method - 2

listt = ['a','b', 'c', 'd', 'e']
string = "abcde"
char = ""

''' para string '''
for i in string:
    char = i+ char  #a + i, ab + i, ....
print(char)

''' para liste '''
left = 0
right = len(listt) - 1
while left< right:
    listt[left], listt[right] = listt[right], listt[left]
    left += 1
    right -= 1
print(listt)
