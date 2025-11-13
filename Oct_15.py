#library
'''
import random as r
print(r.randint(1,10))
'''

import matplotlib.pyplot as plt
#visualization
'''
stu = ['Alice', 'Bob', 'Even', 'David']
marks = [80,75,95,98]
plt.bar(stu, marks)
plt.title('Test Results')
plt.xlabel('Student')
plt.ylabel('Marks')
plt.show()



matches = [1,2,3,4,5]
mason = [1,2,0,3,1]
gary = [0,1,2,3,5]
plt.plot(matches, mason,'r--',label='Mason')
plt.plot(matches, gary,'o-',label='Gary')
plt.title('Goals over matches')
plt.xlabel('Matches')
plt.ylabel('Goals')
plt.legend() # to add legend like: Mason r--
plt.show()
'''
foods = ['sushi','sandwich','noodle','ramen']
votes = [40,10,20,30]
plt.pie(votes,labels=foods,autopct='%1.1f%%',startangle=90)#to turn it into a piecharm
#autopct='%1.1f%%', this is one need to be remember
plt.title('Food')
plt.axis('equal')
plt.show()