import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import tkinter as tk

df = pd.read_csv('world_population.csv')
df.set_index('CCA3', inplace=True)

def test():
    fig = plt.figure()
    ax = fig.add_subplot(projection='3d')
    colors = ['r', 'g', 'b', 'y', 'orange']
    countries = ['USA', 'PAK', 'BRA', 'MEX', 'JPN']
    xs = [1970, 1980, 1990, 2000, 2010, 2015, 2020, 2022]
    # Extract population data for each country
    zs_all = df.loc[countries, [f'{x} Population' for x in xs]].values.tolist()
    yticks = list(range(len(countries), 0, -1))  #[5,4,3,2,1]
    # Plot each country
    for z, c, k in zip(zs_all, colors, yticks):
        ax.bar(xs, z,
               zs = k,
               zdir = 'y',
               color = c,
               alpha = 0.8)

    ax.set_xlabel('Year')
    ax.set_ylabel('Country')
    ax.set_zlabel('Population')
    ax.set_yticks(yticks)
    ax.set_yticklabels(countries)
    plt.show()
