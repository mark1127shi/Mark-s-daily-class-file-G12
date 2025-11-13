# PYTHON LOOP
# for-in loop
# while
'''
mylist = [1,2,3,4,5,6,7,8,9]
newlist = []
for i in mylist: #iterator
    newlist.append(i**2)
print(newlist)
'''
#-----------------------------    Sep_23
'''
for i in range(11):  #start from 0
    print(i)
for i in range(11,1,-1):
    print(i)
#   break
else:
    print(2222) # print sth after for
for i in range(1,100):
    if i <= 79 and i >= 70:
        continue # skip part of loop
        # pass
    else:
        print(i)
else:
    print ('loop done')
'''
#no set
mylist = [1,1,2,2,3,3,3,4,4]
newlist = []
for i in mylist:
    if i in newlist:
        continue
    else:
        newlist.append(i)
print(newlist)

setlist = {0}  #if there is nothing in {}, it will be a dict. But if we put sth it will be a set.
for i in mylist:
    setlist.add(i)
print(setlist)



newstr = []
mystr = 'hello world'
for i in mystr:
    newstr.insert(0,i)
print(newstr)
n = ''
for i in mystr:
    newstr = i + n
print(n)


#vowel count
vowels = ['a', 'e', 'i', 'o', 'u']
mystr = input()
num = 0
for i in mystr:
    if i in vowels:
        num += 1
print(num)



#number reverse
new = str()
num = int(input())
for i in str(num):
    new = i + new
int(new)
print(new)




