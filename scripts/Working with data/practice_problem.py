import requests 
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
# RETRIVING DATA FROM API 

today = datetime.now()
two_week_ago = today - timedelta(days=14)

start_date = two_week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()
print(data)

# MAKING DATAFRAME
daily_data = data['daily']

df = pd.DataFrame({
    "date" : daily_data['time'],
    "max_temp" : daily_data['temperature_2m_max'],
    "min_temp" : daily_data['temperature_2m_min']
})
df['avg_temp'] = (df['max_temp'] + df['min_temp'])/2

print(df)

# VISUALIZING DATA

plt.figure(figsize=(20,10))
plt.plot(df['date'],df['max_temp'], marker = 'o', label = 'max_temp')
plt.plot(df['date'],df['min_temp'], marker = 'o', label = 'min_temp')
plt.plot(df['date'],df['avg_temp'], marker = 'o', label = 'avg_temp')
plt.xlabel('Date')
plt.ylabel('Temprature in °C ')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('../../images/weather_chart_udaipur.png')
plt.show()

# STORING DATA TO CSV FILE

df.to_csv("../../data/udaipur_weather_data.csv")
print("file successfully created ")
