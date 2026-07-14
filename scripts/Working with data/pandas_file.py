import pandas as pd
import data_from_api as d

#--------------------------------------------
# CREATING TABLE (DATAFRAME)

# Extract the daily data
daily_data = d.data['daily']

# Create a DataFrame
df = pd.DataFrame({
    "date" : daily_data['time'],
    "max_temp" : daily_data['temperature_2m_max'],
    "min_temp" : daily_data['temperature_2m_min']
})

# Convert date strings to datetime
df["date"] = pd.to_datetime(df["date"])

print(df)

