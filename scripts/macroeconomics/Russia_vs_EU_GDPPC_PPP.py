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

# Create a slightly wider figure to accommodate point labels cleanly
fig, ax = plt.subplots(figsize=(14, 7))

# Plot lines with markers
ax.plot(years, eu_gdp, marker='o', linewidth=2.5, color='#003399', label='European Union')
ax.plot(years, russia_gdp, marker='s', linewidth=2.5, color='#D52B1E', label='Russia')

# Set y-axis to logarithmic scale
ax.set_yscale('log')

# Annotate each point (EU above the line, Russia below the line)
for x, y_eu, y_ru in zip(years, eu_gdp, russia_gdp):
    ax.annotate(
        f'${y_eu:,}',
        (x, y_eu),
        textcoords="offset points",
        xytext=(0, 6),
        ha='center',
        fontsize=8,
        color='#003399',
        rotation=40
    )
    ax.annotate(
        f'${y_ru:,}',
        (x, y_ru),
        textcoords="offset points",
        xytext=(0, -29),
        ha='center',
        fontsize=8,
        color='#D52B1E',
        rotation=40
    )

# Formatting titles and labels
ax.set_title('GDP per Capita, PPP (1990–2025)', fontsize=14, fontweight='bold', pad=20)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel("Current International $", fontsize=12)

# Set clean, readable y-axis ticks instead of scientific notation (e.g., 10^4)
y_ticks = [8000, 10000, 15000, 20000, 30000, 40000, 50000, 70000]
ax.set_yticks(y_ticks)
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter('${x:,.0f}'))
ax.yaxis.set_minor_formatter(ticker.NullFormatter())  # Hide crowded minor tick labels

# Adjust axis padding so edge labels don't get cut off
ax.set_ylim(6000, 85000)
ax.set_xlim(1988, 2027)

# Add grid, legend, and layout adjustments
ax.grid(True, which='major', linestyle='--', alpha=0.6)
ax.legend(fontsize=11, frameon=True, loc='upper left')
plt.xticks(range(1990, 2026, 5))
plt.tight_layout()

# Display the chart
plt.show()
