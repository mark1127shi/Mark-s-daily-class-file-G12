import matplotlib.pyplot as plt
import numpy as np

# Data preparation
years = [2019, 2020, 2021, 2022, 2023]

# Oil export revenues of five major OPEC countries (billion USD)
saudi_arabia = [182, 120, 185, 248, 210]
iraq = [88, 52, 82, 115, 98]
uae = [78, 50, 80, 112, 95]
kuwait = [62, 38, 58, 86, 72]
nigeria = [42, 25, 38, 52, 45]

# Brent crude annual average prices (USD/barrel)
oil_prices = [64.2, 41.8, 70.9, 99.0, 82.4]

# Create chart
fig, ax1 = plt.subplots(figsize=(14, 8))

# Plot oil export revenue lines
ax1.plot(years, saudi_arabia, 'o-', linewidth=2.5, label='Saudi Arabia', color='#1f77b4')
ax1.plot(years, iraq, 's-', linewidth=2.5, label='Iraq', color='#ff7f0e')
ax1.plot(years, uae, '^-', linewidth=2.5, label='UAE', color='#2ca02c')
ax1.plot(years, kuwait, 'd-', linewidth=2.5, label='Kuwait', color='#d62728')
ax1.plot(years, nigeria, 'v-', linewidth=2.5, label='Nigeria', color='#9467bd')

ax1.set_xlabel('Year', fontsize=12, fontweight='bold')
ax1.set_ylabel('Oil Export Revenue (Billion USD)', fontsize=12, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.legend(loc='upper left', fontsize=10)

# Create second y-axis for oil prices
ax2 = ax1.twinx()
ax2.plot(years, oil_prices, 'o--', linewidth=3, label='Brent Crude Price',
         color='black', markersize=8, alpha=0.8)
ax2.set_ylabel('Crude Oil Price (USD/Barrel)', fontsize=12, fontweight='bold')

# Set title and formatting
plt.title('Oil Export Revenues of Major OPEC Countries vs. Oil Price Trends (2019-2023)',
          fontsize=14, fontweight='bold', pad=20)

# Optimize layout
fig.tight_layout()
plt.show()
