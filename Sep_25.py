# multiplication quize game
# (1.9) * (1,9) = ?
# until the player answer 5 correct questions
import random
'''
counter = 0
times = 0
while counter < 5:
    a = random.randint(1, 9)
    b = random.randint(1, 9)
    c = a * b
    print(a, 'times', b)
    times += 1
    ans = int(input())
    if ans == c:
        counter += 1
    else:
        print('you wrong. The answer is', c)
else:
    print('You win and you use',times,'times')
'''
#Rolling the dice
#two dics - 1 , 6
#roll the dices until 10 times of same num show up
#count how many times used
t = 0
c = 0
while c < 10:
    t += 1
    a = random.randint(1, 6)
    b = random.randint(1, 6)
    if a == b:
        c += 1
        print(a)
    else:
        continue
print ('times you experienced', t)