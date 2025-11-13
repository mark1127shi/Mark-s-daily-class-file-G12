import os   #operating system
'''
print(os.path.exists('test.txt'))
if os.path.exists('test.txt'):
    os.remove('test.txt')  #to remove a file
else:
    print('test.txt')
print(os.cpu_count())
'''
with open('test.txt') as f:
    print(f.readline())# read only one line (line 1).
    # use loop to read every line.
    print(f.read(10))# first n charteracter in the file

'''
os.remove('file.txt')
f = open('file.txt','x')
with open ('file.txt','a') as f:
    while True:
        name = input('name:')
        if name == 'stop':
            break
        grade = input('grade:')
        f.write(f'{name}:{grade}\n')
        # f string allows the use of variable name
        #\n means that change to a new line
with open ('file.txt','r') as f:
    print(f.read())

for i in range(1,11):
    i = str(i)
    i = i + ".txt"
    f = open (i,'xt')
'''
if os.path.exists('even.txt'):
    with open('even.txt','w') as f:
        for i in range(1,101):
            f.write(f'{i}\n')
else:
    with open('even.txt','a') as f:
        for i in range(1,101):
            f.write(f'{i}\n')
with open ('even.txt','r') as f:
    print(f.read())


