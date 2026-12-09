vow = ['a', 'e','i','o','u']
vow_count = 0
vow_list = []
cons_count = 0
cons_list = []
text = input("Enter text")
text = text.lower()
for i in text:
    if i in vow:
        vow_count += 1
        vow_list.append(i)
    elif i in ['']:  #or else u can create a list of these and loop the   list for existence like below
        
        # elif in [',','.',' ', '1','2','3','4','5','6','7','8','9']
        
        continue
    
        # Don't write: elif i == " " or "," or ".": 
        # Because "," is a non-empty string, Python always evaluates it as True,
        # which triggers continue for every non-vowel and skips the else block..
        
    else:
        cons_count += 1
        cons_list.append(i)
print("Vowels = ", vow_count, 'Consonents = ', cons_count)
print("vowels = ", vow_list, " Consonents= ", cons_list)
