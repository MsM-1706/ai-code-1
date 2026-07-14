import matplotlib.pyplot as plt
import pandas_file as pf

#VISUALISING DATA


# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(pf.df['date'], pf.df['max_temp'], marker='o', label='Max Temp')
plt.plot(pf.df['date'], pf.df['min_temp'], marker='o', label='Min Temp')
# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout() #extend image to let all lables and titles to appear crearly on image without cut 

# Save the plot
plt.savefig('weather_chart.png')
plt.show()


