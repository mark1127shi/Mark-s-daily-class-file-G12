#list

def f():
    print("hello")
d = [1,2,3,4,f()] # square bracket
print(d[::2])
b = 'hello'
c  = b.replace('l','w')
print(c)
d.append(10)# add a thing
d.insert(99,999)
d.pop(0) #remove a thing according to its index
print(d)
txt = 'welcome to python'
TXT = txt.split(' ')# separator
print(TXT)
TXT[0] = 'python'
print(TXT)
