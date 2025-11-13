#use CSV
'''
import csv
import matplotlib.pyplot as plt
import pandas
#step 1: write the data to csv
data = [
    ['Name','Mark'],
    ['John',80],
    ['Mary',70],
    ['Jason',90],
    ['Jane',60],
]
with open('stu_mark.csv','w',newline='') as file:
    writer = csv.writer(file)
    writer.writerows(data)

#step 2: Reading the csv file
df = pandas.read_csv('stu_mark.csv')

#step 3: visualize
plt.bar(df['Name'],df['Mark'])
plt.title('Student Mark')
plt.xlabel('Name')
plt.ylabel('Mark')
#make it more readable
# TO add the number at the top of each bar
for i,value in enumerate(df['Mark']):
    plt.text(i,value +1, str(value),ha='center')
plt.show()
'''
import csv
import pandas as pd
import random
import matplotlib.pyplot as plt
namelist = ['A','B','C','D','E','F','G','H','I','J']
#create a CSV file with name and mark columns
#generate plot chat to show the 2 groups, one group in red,
mark = []
for _ in range(10):
    mark.append(random.randint(0,100))
with open('mark.csv','w',newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Name','Mark'])
    for i in range(len(namelist)):
        writer.writerow([namelist[i],mark[i]])

df = pd.read_csv('mark.csv')
colors = ['red' if m >= 50
          else 'blue' for m in df['Mark']]
labels = ['>= 50' if m >= 50
          else '< 50' for m in df['Mark']]
print(labels)
plt.bar(df['Name'],df['Mark'], color = colors,label = labels)
for i,value in enumerate(df['Mark']):
    plt.text(i,value +1, str(value),ha='center')
plt.title('Student Mark')
plt.xlabel('Name')
plt.ylabel('Mark')
plt.show()

