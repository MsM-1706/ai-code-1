import os 
import pandas_file as pd
#SAVING TO CSV FILE

# creating a folder
if not os.path.exists('data'):
    os.makedirs('data')
# saving to csv file
pd.df.to_csv('data/paris_weather_data.csv',index=False)
print("file created successfully ")
