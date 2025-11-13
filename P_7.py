'''
Checkbutten > choice multiple
Radiobutton > choice one
#Button
-------------------------------------------------
button = tk.Button(show,
                   text = "Click Me to Stop",
                   activebackground = "white",
                   activeforeground = "blue",
                   height = 2,
                   font = ("Times New Roman", 20),
                   width = 25,
                   command = show.destroy)
button.pack()

#progressbar widget
progress = ttk.Progressbar(show,
                           orient = 'horizontal',
                           length = 300,
                           mode = 'determinate')
progress.pack()
start_button = tk.Button(show,
                         text = "Start",
                         command = start_progressbar)
start_button.pack(pady = 1)
'''
import os
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk, filedialog, scrolledtext, messagebox
from tkinter.ttk import *
import time
import kagglehub # database
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import csv
import subprocess
from Eric import *
import shared_data
from fontTools.ttLib.tables.grUtils import entries
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from mpl_toolkits.mplot3d.proj3d import world_transformation
from pytz import country_names
from shared_data import user_inputs
from Mark import test


def on_submit(): #get the user's input in a list called user_inpots
    global user_inputs
    user_inputs = [entry.get() for entry in entries]
    shared_data.user_inputs = user_inputs
    print(user_inputs) #test

def continue_process(evevt = None):
    label_new_window.config(text = 'Process continued')

def open_new_window_for_Compare_CO2_emission():
    global progress, label_new_window, start_button, entries, new_window

    new_window = tk.Toplevel(show)
    new_window.title("Compare CO₂ Emission Trends")
    new_window.geometry("800x600")
    label_new_window = tk.Label(new_window,
                                text = "Enter 5 Country Names:")
    label_new_window.pack(pady = 20)
    entries = []
    for i in range (5):
        entry = tk.Entry(new_window,width = 30)
        entry.pack()
        entries.append(entry)
    tk.Button(new_window, text="Submit",
              command = on_submit).pack(pady=10)
    on_submit()
    values = user_inputs

    #progressbar
    progress = ttk.Progressbar(new_window,
                               orient = 'horizontal',
                               length = 300,
                               mode = 'determinate')
    progress.pack()
    start_button = tk.Button(new_window,
                             text = "Start",
                             command = start_progressbar1) #everything
    start_button.pack(pady=1)

def on_submit1():
    year = [i+1960 for i in range(60)]
    country_name = entry.get().strip()
    df = pd.read_csv('gdp.csv')
    df_emissions = pd.read_csv('co2_emissions_kt_by_country.csv')
    if country_name in df['Country Name'].values:
        num_country = df.loc[df['Country Name'] == country_name]
    else:
        messagebox.showerror("Error", "Country Name not found")
    values_GDP = pd.to_numeric(num_country.iloc[0, 2:62]).tolist()

    index_list = df_emissions.index[df_emissions['country_name'].str.lower().str.strip() == country_name.lower().strip()].tolist()
    if df_emissions.loc[index_list].empty:
        print('The country you entered does not exist')
    else:
         print(index_list)

    values_emissions = pd.to_numeric(df_emissions.iloc[index_list, 3]).tolist()
    print(values_GDP)
    plt.plot(year,values_GDP, label = f'GDP of {country_name}')
    plt.plot(year,values_emissions, label = f'Total CO2 emissions of {country_name}')
    plt.xlabel('year')
    plt.ylabel('GDP & emission')
    plt.legend()
    plt.show()

def open_new_window_for_Correlate_GDP_with_emissions():
    global progress, label_new_window, start_button, num_country, entry
    new_window = tk.Toplevel(show)
    new_window.title("Correlate GDP with emissions")
    new_window.geometry("800x600")
    label_new_window = tk.Label(new_window, text = "Correlate GDP with emissions")
    label_new_window.pack()
    # to realize a function to press 'enter' to continue
    entry = tk.Entry(new_window, width=30)
    entry.pack(pady=10)
    tk.Button(new_window, text="Enter",
              command=on_submit1).pack(pady=2)

def open_new_window_for_Plot_global_population_growth():
    global progress, label_new_window, selected_country, label, v, canvas, df, country_list, ax, canvas_plot
    new_window = tk.Toplevel(show)
    new_window.title("New Window")
    new_window.geometry("800x600")
    label_new_window = tk.Label(new_window,
                                text = "Plot global population growth",
                                font = ('Arial', 20))
    label_new_window.pack()
    df = pd.read_csv('world_population.csv')
    country_list = df.loc[:,'Country/Territory'].tolist()
    print(country_list)
    df.set_index('Country/Territory', inplace=True)
    # Add scrollbar using a canvas
    left_frame = tk.Frame(new_window)
    left_frame.pack(side = 'left',
                    fill = 'y')
    canvas = tk.Canvas(left_frame, height=800,
                       width=200,
                       bg='white')
    scrollbar = tk.Scrollbar(left_frame,
                             orient = tk.VERTICAL,
                             command = canvas.yview)
    canvas.configure(yscrollcommand = scrollbar.set)
    canvas.pack(side = 'left',
                fill = 'y',)
    scrollbar.pack(side = 'right',
                   fill = 'y',)
    scrollable_frame = tk.Frame(canvas)
    scrollable_frame.bind('<Configure>', configure_scroll_region)
    # Add the frame to the canvas
    canvas.create_window((0, 0),
                         window = scrollable_frame,
                         anchor = 'nw')
    canvas.bind_all('<MouseWheel>', on_mousewheel)
    # CREATE THE PLOT AND BUTTOM
    v = tk.StringVar()
    fig, ax = plt.subplots()
    for i in country_list:
        radio = tk.Radiobutton(scrollable_frame,
                               text = i,
                               variable = v,
                               command = on_radio_select,  #lambda: to wait until be click
                               value = i,)
        radio.pack(anchor='w')
    label = tk.Label(new_window,
                     text = "Selected Country: None")
    label.pack(pady = 10)
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    right_frame = tk.Frame(new_window)
    right_frame.pack(side="right",
                     fill="both",
                     expand=True)
    canvas_plot = FigureCanvasTkAgg(fig,
                                    master = right_frame)
    canvas_plot.get_tk_widget().pack(fill = tk.BOTH,
                                     expand = True)
    canvas_plot.draw()

def on_mousewheel(event):
    canvas.yview_scroll(-1*(event.delta//120), 'units')

def configure_scroll_region(event):
    canvas.configure(scrollregion=canvas.bbox('all'))

def on_radio_select():
    global selected_country, ax
    selected_country = v.get()
    label.config(text = "Selected Country: " + selected_country)
    print(selected_country)
    # create the plot
    years = ['1970', '1980', '1990', '2000', '2010', '2015', '2020', '2022']
    years_list = [] # to load the correct name in csv file
    for i in years:
        years_list.append(f'{i} Population')
    num = df.loc[selected_country, years_list].values.tolist()
    print(num)
    pure_int_list = [int(i) for i in num]
    print(pure_int_list)
    ax.clear()
    ax.plot(years, pure_int_list,
            marker = 'o')
    ax.set_xlabel('Year')
    ax.set_ylabel('Population')
    ax.set_title(selected_country)
    canvas_plot.draw()

def open_new_window_for_Compute_percapita_CO2():
    global progress, label_new_window, combobox, combobox2, new_window, result_label
    new_window = tk.Toplevel(show)
    new_window.title("New Window")
    new_window.geometry("800x600")
    new_window
    label_new_window = tk.Label(new_window, text="Plot global population growth")
    label_new_window.pack(pady=20)
    df = pd.read_csv('world_population.csv')
    combobox = ttk.Combobox(new_window,
                            values = df['Country/Territory'].unique().tolist(),
                            state = 'readonly')
    combobox2 = ttk.Combobox(new_window,
                             values = [1970,1980,1990,2000,2010,2015],
                             state = 'readonly')
    submit2 = tk.Button(new_window,
                        text="Submit",
                        command = on_submit2)
    result_label = tk.Label(new_window,
                            text = '',
                            font = ('Courier', 20),)
    table_button = tk.Button(new_window,
                             text = "plot of this country for CO2 emmision per capita",
                             command = make_plot_button)
    combobox2.pack()
    combobox2.set(1970)
    combobox.pack()
    combobox.set(df['Country/Territory'].unique()[0])
    submit2.pack(pady=10)
    table_button.pack()
    result_label.pack(pady=20)

    global df_population, df_co2
    df_population = df.set_index('Country/Territory')
    df_co2 = pd.read_csv('co2_emissions_kt_by_country.csv').set_index('country_name')

    #emission = df2.loc[country_name, ]

def make_plot_button():
    on_submit2() # get the data and help avoid the error
    result_list = []
    year_range = [1970,1980,1990,2000,2010,2015]
    for i in year_range:
        pop_column = f'{i} Population'
        population = df_population.loc[country_name, pop_column]
        emission = df_co2.loc[country_name, 'value'].tolist()
        emission = emission[i - 1960]
        result = emission / int(population)
        result_list.append(result)
    plt.plot(year_range, result_list, label = f'CO2 emissions per capita trends of {country_name}')
    plt.xlabel('year')
    plt.ylabel('CO2 emissions per capita')
    plt.show()

def on_submit2():
    global country_name, year
    country_name = combobox.get().strip()
    year = str(combobox2.get())
    pop_column = f'{year} Population'
    population = df_population.loc[country_name, pop_column]

    try:
        emission = df_co2.loc[country_name, 'value'].tolist() # from 1960 to 2019 because every country is same timeline
    except KeyError:
        messagebox.showerror("Error", f"CO2 data of {country_name}({year}) not found")
        return
    print(type(emission),emission,population)  #test
    emission = emission[int(year)-1960]
    result = emission / int(population)
    print(result) #test
    result_label.config(text = f'{country_name} population in {year}: {population}\nPer capita CO2: {result:.6f} ')

def start_progressbar1():
    start_button.config(state = 'disabled')
    progress.start()
    for i in range(101):
        time.sleep(0.01)
        progress['value'] = i
        show.update()
    progress.stop()
    new_window.after(100, run_main_CO2_emissions_tendency)

def start_progressbar3():
    progress.start()
    for i in range(101):
        time.sleep(0.01)
        progress['value'] = i
        show.update()
    progress.stop()
    progress.pack_forget()
    label_new_window.pack_forget()
    start_button.pack_forget()

def run_main_CO2_emissions_tendency():
    # get user input from GUI
    global country_names
    country_names = user_inputs
    if len(country_names) != 5:
        messagebox.showerror("Error","5 country names.")
        start_button.config(state = 'normal')
        return

    try:
        main_CO2_emissions_tendency()
    except Exception as e:
        messagebox.showerror("Error",f'wrong:\n{e}')
    finally:
        start_button.config(state = 'normal')

def Compare_CO2_emission(): #compare the data from 2000-2019
    Entry_new_window = tk.Entry(new_window,
                                text = "Enter the name of the country")
    Entry_new_window.pack(padx = 10)
    entries = []
    entries.append(Entry_new_window)
    tk.Button(new_window, text = "Enter",
              command = on_submit).pack(pady = 2)
    on_submit()
    country_name = user_inputs[0]
    #to search in the  gdp.csv
    df_emission = pd.read_csv('gdp.csv')
    if country_name in df['Country Name'].values:
        num_country = df.loc[df['Country Name'] == country_name]
    print(num_country)


#Application
show = tk.Tk(screenName = None, #default
          baseName = None, #default
          className = 'Project 7',
          useTk = 1) #default
#Label
w = tk.Label(show, text="Welcome to Mark and Eric's project",
             highlightcolor="blue",
             font = ("Times New Roman", 20),
             background = None)
w.pack()

#Add a pic on the home page
img = Image.open('poster_earth.png')
img.thumbnail((1000, 600))
photo = ImageTk.PhotoImage(img)
label1 = tk.Label(show, image = photo)
label1.image = photo
label1.pack(expand = True)
'''
#Add a pic on the home page
img = Image.open('Toaru.png')
img = ImageTk.PhotoImage(img)
canvas = tk.Canvas(show,
                   width = 600,
                   height = 400,)
canvas.pack(side = tk.LEFT,
            fill = tk.BOTH,
            expand = True)
#Add scrollbar
scroll_y = tk.Scrollbar(show,
                        orient = tk.VERTICAL,
                        command = canvas.yview)
scroll_y.pack(side = tk.RIGHT,
              fill = tk.Y)
canvas.config(yscrollcommand = scroll_y.set)
canvas.create_image(0, 0, image=img)
canvas.config(scrollregion = canvas.bbox("all"))
'''

# menu part
menu = tk.Menu(show)
show.config(menu = menu)
mainmenu = tk.Menu(show,
                tearoff = 0)
menu.add_cascade(label = 'Menu',
                 menu = mainmenu)
mainmenu.add_command(label = 'Compare CO2 emission trends for 5 countries',
                     command = open_new_window_for_Compare_CO2_emission)
mainmenu.add_command(label = 'Compare CO2 emission trends for 5 countries(Sample(3-D))',
                     command = test)
mainmenu.add_command(label = 'Correlate GDP with emissions',
                     command = open_new_window_for_Correlate_GDP_with_emissions)
mainmenu.add_command(label = 'Plot global population growth',
                     command = open_new_window_for_Plot_global_population_growth)
mainmenu.add_command(label = 'Compute per-capita CO2 by country',
                     command = open_new_window_for_Compute_percapita_CO2)
mainmenu.add_separator()
mainmenu.add_command(label = 'Exit',
                     command = show.destroy)
show.mainloop()
