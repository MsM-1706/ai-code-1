import requests
from datetime import datetime , timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

# RETRIVING DATA FROM API
today = datetime.now()
week_ago = today - timedelta(days=7)

start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()

#--------------------------------------------
# CREATING TABLE (DATAFRAME)

# Extract the daily data
daily_data = data['daily']

# Create a DataFrame
df = pd.DataFrame({
    "date" : daily_data['time'],
    "max_temp" : daily_data['temperature_2m_max'],
    "min_temp" : daily_data['temperature_2m_min']
})

# Convert date strings to datetime
df["date"] = pd.to_datetime(df["date"])

print(df)

#=============================================

#VISUALISING DATA


# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')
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

#====================================================

#SAVING TO CSV FILE

# creating a folder
if not os.path.exists('data'):
    os.makedirs('data')
# saving to csv file
df.to_csv('data/paris_weather_data.csv',index=False)
print("file created successfully ")
