'''
num = 2
sum = 0
while num <=6:
    num += 1
    if num % 2 == 0:
        continue  #start form beginning
    else:
        sum += num
else:
    sum //= 2
print(sum)
'''
# File open
# open()   r:read  a:applend   w:write   x: create
f = open('test.txt','w')
print(f.write('hello1234'))
f = open('create.txt','x')


