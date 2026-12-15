#Method-1, not O(n), but SET removes duplicates. For ex., if text1 == aab and text2 == abb. then the o/p will be IS ANAGRAM, cuz text 1 and 2 are treated as 'ab' only 
'''
text1 = input("Enter Text: ")
text2 = input("Enter Text: ")
seen = set()
if len(text1) != len(text2):
    print("Not Anagram")
else: 
    for letter in text1:
        if letter in seen:
            continue
        else:
            seen.add(letter)
    for letter2 in text2:
        if letter2 in seen:
            continue
        else:
            print("Not anagram")
            break
    print("Is anagram")
'''


#Method-2, using collections/counter
'''
from collections import Counter as count
text1 = input("Enter text1: ")
text2 = input("Enter text2: ")
if count(text1) == count(text2):
    print("Given 2 texts are ANAGRAMs")
else:
    print("Given 2 texts are not ANAGRAMs")
'''


#Method-3, without using builtin functions
text1 = input("Enter text1: ")
text2 = input("Enter text1: ")

len1 = 0
for _ in text1:
    len1 += 1
len2 = 0
for _ in text2:
    len2 += 1

if len1 != len2:
    print("Not Anagram")
else:
    seen = {}
    for char1 in text1:
        if char1 in seen:
            seen[char1] += 1
        else:
            seen[char1] = 1
    is_anagram = True
    for char2 in text2:
        if char2 in seen and seen[char2]>0:
            seen[char2] -= 1        #LOOK BELOW COMMENT FOR BETTER UNDERSTANDING
            continue
        else:
            is_anagram = False
            break
    if is_anagram:
        print("Is anagram")
    else:
        print("Not anagram")

'''
Suppose text1 = "aab", so seen starts as {'a': 2, 'b': 1}:
Step 1: (char2 = 'a'): 'a' has count 2 (greater than zero) seen['a'] becomes 1.
Step 2 (char2 = 'b'): 'b' has count 1 (greater than zero) seen['b'] becomes 0.
Step 3 (char2 = 'b'): 'b' is in seen, but seen['b'] is now 0 (not greater than zero) hits else:, sets is_anagram = False, and breaks out.
'''












