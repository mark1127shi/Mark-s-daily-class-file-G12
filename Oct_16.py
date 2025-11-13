import matplotlib.pyplot as plt
from matplotlib import colors

'''
with open('temp.txt', 'a') as f:
    while True:
        user = input('enter the data')# use ' ' to split
        if user.strip().lower() == 'quit':
            break
        f.write(f'{user}\n')
with open('temp.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]
day_ = []
temp_ = []
for i in lines:
    day, temp = i.split()
    day_.append(day)
    temp_.append(float(temp))
colors = ['red' if t > 0
          else 'blue' for t in temp_]
# TO add the number at the top of each bar
for i,value in enumerate(temp_):
    plt.text(i,value, str(value),ha='center')
plt.xlabel('day')
plt.ylabel('temp')
plt.ylim(-10,50)
plt.bar(day_, temp_, color = colors)
plt.show()
'''
with open('player.txt', 'a') as f:
    while True:
        user = input('enter the name')
        if user.strip().lower() == 'quit':
            break
        user2 = input('enter the percentage')
        f.write(f'{user},{user2}\n')
with open('player.txt', 'r') as f:
    dict ={}
    for line in f:
        name, percentage = line.split(',')
        dict[name] = float(percentage)
plt.pie(list(dict.values()),
        labels = list(dict.keys()),
        autopct = '%1.1f%%',
        startangle = 90
)
plt.title('the pct of the favourate player vote in NBA')
plt.axis('equal')
plt.show()






