import pandas as pd
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv('C:\\Users\\mosta\\OneDrive\\Desktop\\train.csv')
print(df)

# 1.Trend


# Checking Types
print(df.dtypes)

# Converting Column `Date` From Object to Datetime
df['Date'] = pd.to_datetime(df['Date'])
print(df.dtypes)

# Extracting Year & Month
df['Month'] = df['Date'].dt.to_period('M')

# Monthly Total Revenue by All Stores & Departments
monthly_sales = (
    df.groupby('Month', as_index=False)['Weekly_Sales']
        .sum()
        .sort_values('Month')
)

# Convert Period to Timestamp
monthly_sales['Month'] = monthly_sales['Month'].dt.to_timestamp()

# Visualization 
plt.figure(figsize=(12,6))
plt.plot(monthly_sales['Month'], monthly_sales['Weekly_Sales'], label='Monthly Sales')
plt.title('Monthly Total Sales')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


# 2.Moving Averages

# 3-Month Moving Average
monthly_sales['MA-3'] = monthly_sales['Weekly_Sales'].rolling(window=3).mean()

# 12-Month Moving Average
monthly_sales['MA-12'] = monthly_sales['Weekly_Sales'].rolling(window=12).mean()

# Visualization
plt.figure(figsize=(12,6))
plt.plot(monthly_sales['Month'], monthly_sales['Weekly_Sales'], label='Monthly Sales', alpha=0.6)
plt.plot(monthly_sales['Month'], monthly_sales['MA-3'], label='3-Month MA', linewidth=2, marker='o')
plt.plot(monthly_sales['Month'], monthly_sales['MA-12'], label='12-Month MA', linewidth=2, marker='s')
plt.title('Monthly Sales with Moving Averages')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


# 3.Seasonal Patterns

# Extract Month Number
monthly_sales['Month_Num'] = monthly_sales['Month'].dt.month
monthly_sales['Year'] = monthly_sales['Month'].dt.year

# Average Sales by Month
seasonality = (
    monthly_sales.groupby('Month_Num')['Weekly_Sales']
    .mean()
    .reset_index()
)

# Visualization
plt.figure(figsize=(10,5))
plt.bar(seasonality['Month_Num'], seasonality['Weekly_Sales'], alpha=0.7)
plt.title('Average Sales by Month')
plt.xlabel('Month')
plt.ylabel('Average Sales')
plt.xticks(range(1,13), 
           ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()


# 4.Revenue by Product Category (Dept) Over Time

# Top 5 Product Category (Dept)
top5 = (
    df[df['Dept'].isin(
        df.groupby('Dept')['Weekly_Sales'].sum().nlargest(5).index
        )]
    .groupby(['Month','Dept'])['Weekly_Sales']
    .sum()
    .unstack()
)

# Visualization
top5.plot(subplots=True, figsize=(12,10), layout=(3,2), sharex=True)
plt.suptitle("Top 5 Departments", fontsize=16)
plt.tight_layout()
plt.show()







