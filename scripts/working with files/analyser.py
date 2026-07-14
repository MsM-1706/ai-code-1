import os
import pandas as pd
import json

# loading data from csv file using pandas

df = pd.read_csv("data.csv")
# performing operations and creating new field
df['Total'] = df['Quantity'] * df['Per Price']

# saving in json format
df.to_json("output/final_data.json",orient="records",index=2)
print("json file created\n")
# saving in excel format
df.to_excel("output/final_data.xlsx",index=False)
print("excel file created\n")
# saving in csv format
df.to_csv("output/final_data.csv",index=False)
print("csv file created\n")


# loading final_data file

# CSV
df = pd.read_csv('output/final_data.csv')

# JSON
df = pd.read_json('output/final_data.json')
# or for simple JSON:
with open('output/final_data.json', 'r') as f:
    jdata = json.load(f)
type(jdata)
# Excel
df = pd.read_excel('output/final_data.xlsx')



