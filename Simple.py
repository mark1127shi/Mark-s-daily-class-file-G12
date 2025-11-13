import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('co2_emissions_kt_by_country.csv')
year = ['2000', '2005', '2010', '2015', '2019']
num_needed = [40,45,50,55,59,100,105,110,115,119,160,165,170,175,179,220,225,230,235,239,280,285,290,295,299]
plt.xlabel('Year')
plt.ylabel('CO₂ Emissions (kt)')
plt.title('CO₂ Emission Trends')
#    bottom, top = plt.ylim()
#    plt.ylim(bottom,top) #34344006 is the world emission
plt.plot(year, needed_value_list[0:5],
             'o-',
             markersize=2,
             color='blue',
             label='1')
plt.plot(year, needed_value_list[5:10],
             'o--',
             markersize=2,
             color='red',
             label='2')
plt.plot(year, needed_value_list[10:15],
             '-',
             markersize=2,
             color='yellow',
             label='3')
plt.plot(year, needed_value_list[15:20],
             '-',
             markersize=2,
             color='black',
             label='4')
plt.plot(year, needed_value_list[20:25],
             '-',
             markersize=2,
             color='orange',
             label='5')
plt.legend()
plt.tight_layout()
 plt.show()

