import pandas as pd

file_path = "C:\\Users\\user\\Desktop\\AI\\Portfolio\\python_basic_weather\\datasets\\melbourne 1 year weather.csv"

try:
    df = pd.read_csv(file_path, encoding='latin1')  # Specify the Encoding with latin1
    print(df)
except UnicodeDecodeError as e:
    print(f"Encoding error: {e}")
    
# rename or check columns    
#print(df.columns)  # uncomment to see column names

# ensure date column is datetime
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# keep only rows with valid date and temperatures
# cleaning data purpose
df = df.dropna(subset=["Date", 
                       "Minimum temperature (°C)", 
                       "Maximum temperature (°C)"])

# rename a columns of temperature
df = df.rename(columns={"Minimum temperature (°C)":"temp_min",
                        "Maximum temperature (°C)":"temp_max"})

# convert temps to numeric
df["temp_min"] = pd.to_numeric(df["temp_min"], errors="coerce")
df["temp_max"] = pd.to_numeric(df["temp_max"], errors="coerce")

# cleaning data again
df = df.dropna(subset=["Date","temp_max","temp_min"])

# Sort data with date
df = df.sort_values("Date")
print(df)
# Add a column for daily average
df["temp_avg"] = round((df["temp_max"] + df["temp_min"]) / 2, 1)

# Calculate 
highest = df["temp_max"].max()    # Highest
hottest_day = df.loc[df["temp_max"].idxmax(), "Date"].date()    # Hottest Day
lowest = df["temp_min"].min()     # Lowest
coldest_day = df.loc[df["temp_min"].idxmin(), "Date"].date()    # Coldest Day
average = round(df["temp_avg"].mean(), 2)   # Average

# Entire Status
print("============ Summary for the year 2023 ============")
print(f"The Hottest day: {hottest_day} & Temperature: {highest} [°C]")
print(f"The Coldest day: {coldest_day} & Temperature: {lowest} [°C]")
print(f"Average temperature for the whole period: {average} [°C]")

# Monthly Status
df["Month"] = df["Date"].dt.to_period("M")    # Change a format from date to Monthly

monthly_avg = df.groupby("Month")["temp_avg"].mean()    # groupby with Month for temp_avg column
monthly_max = df.groupby("Month")["temp_max"]           # groupby with Month for temp_max column
monthly_hottest = df.loc[monthly_max.idxmax(), ["Date","temp_max"]]
monthly_hottest_ind = monthly_hottest.set_index("Date") # Date column set as index

print("\n=== Monthly Average Temperature ===")
print(round(monthly_avg),2)

print("\n=== Hottest Day Each Month ===")
print(monthly_hottest_ind)