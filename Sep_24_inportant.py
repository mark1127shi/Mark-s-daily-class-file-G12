'''
num = int(input())
length = len(str(num))
def digit(num):
    digit = 0
    for i in range(length):
        num //= 10
        if num > 1:
            digit += 1
        else:
            return digit
print(digit(num))





num = int(input())
def digit(num):
    for i in range(1,num+1):
        num //=10
        if num == 0:
            return i
print(digit(num))
def rev(num):
    newnum = 0
    for i in range (digit(num)):
        newnum = newnum * 10 + num % 10
        num //= 10
    print(newnum)
rev(num)
'''
# break   continue

'''
for i in range(1,101):
    if i % 3 == 0 and i % 5 == 0:
        print(i,"fizzbuzz")
    elif i % 3 == 0:
        print(i,'buzz')
    elif i % 5 == 0:
        print(i,'fizz')
'''
# create a random num between 0 and 10
# play 5 times to guess
# a hint will be provided
import random
ran = 3     #random.randint(0,100)
counter = 0
for i in range(5):
    counter += 1
    player = int(input())
    if player == ran:
        print("You win, and you use",counter,"times")
        break
    elif ran < player:
        print("the number you provide is too big")
    elif ran > player:
        print("the number you provide is too small")
else:
    print("You lose, the number is",ran)




