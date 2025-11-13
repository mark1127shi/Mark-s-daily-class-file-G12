import matplotlib.pyplot as plt
from tkinter import messagebox
import pandas as pd
import numpy as np
import csv
import shared_data

def CO2_emissions_tendency_get_the_num_from_five_countries():
    global needed_num_list
    df = pd.read_csv('co2_emissions_kt_by_country.csv')
    country_name_list_dict = {}
    #store into a dictionary   country_names[i]
    country_names = shared_data.user_inputs
    for i in range (5):
        index_list = df.index[df['country_name'].str.lower().str.strip() == country_names[i].lower().strip()].tolist()
        if df.loc[index_list].empty:
            messagebox.showinfo('Error', f'No country named {country_names[i]} found')
            print('The country you entered does not exist')
        else:
            country_name_list_dict[f'country_{country_names[i]}_index_list'] = index_list
    LIST_Country = []
    ListOfCountry = list(country_name_list_dict.values())
    #to get the index we want
    for i in ListOfCountry:
        LIST_Country += i
    needed_num_list = []
    int_num_needed = [40,45,50,55,59,100,105,110,115,119,160,165,170,175,179,220,225,230,235,239,280,285,290,295,299]
    for i in int_num_needed:
        needed_num_list.append(LIST_Country[i])

def main_CO2_emissions_tendency():
    CO2_emissions_tendency_get_the_num_from_five_countries()
    df = pd.read_csv('co2_emissions_kt_by_country.csv')
    needed_value_list = []
    needed_value_list_old = df.iloc[needed_num_list, 3].tolist()
    year = ['2000', '2005', '2010', '2015', '2019']
    for i in needed_value_list_old:
        needed_value_list += [float(f'{i:.1f}')]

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



