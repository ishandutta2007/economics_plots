import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# Data sorted chronologically from 1990 to 2025
years = [
    1990, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015,
    2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025
]

russia_gdp = [
    8028, 16648, 20164, 19390, 20490, 22790, 24274, 26020, 25688, 23994,
    24012, 25778, 28629, 30964, 31491, 38638, 40933, 44299, 47686, 49568
]

eu_gdp = [
    14967, 31125, 32580, 31951, 32995, 34667, 35111, 36289, 37363, 38552,
    40894, 43031, 45055, 48588, 47566, 51968, 58573, 61546, 63808, 65503
]

# Create the plot
fig, ax = plt.subplots(figsize=(11, 6))

# Plot lines with markers
ax.plot(years, eu_gdp, marker='o', linewidth=2.5, color='#003399', label='European Union')
ax.plot(years, russia_gdp, marker='s', linewidth=2.5, color='#D52B1E', label='Russia')

# Formatting titles and labels
ax.set_title('GDP per Capita, PPP (1990–2025)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel("Current International $", fontsize=12)

# Format y-axis with dollar signs and commas
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter('${x:,.0f}'))

# Add grid, legend, and adjust layout
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend(fontsize=11, frameon=True, loc='upper left')
plt.xticks(range(1990, 2026, 5))  # Ticks every 5 years for readability
plt.tight_layout()

# Display the chart
plt.show()
