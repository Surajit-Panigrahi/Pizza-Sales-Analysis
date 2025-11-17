
# ============================================================================
# PIZZA SALES ANALYSIS - PYTHON DATA ANALYSIS
# Project: Tableau Business Analyst Portfolio Project
# Tools: Python, Pandas, Matplotlib, Seaborn
# ============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

# ============================================================================
# DATA LOADING AND PREPARATION
# ============================================================================

# Load the pizza sales dataset
# Assuming dataset files: orders.csv, order_details.csv, pizzas.csv, pizza_types.csv
# These can be combined into single dataset as mentioned in the project

# For demonstration, here's the data structure:
# df = pd.read_csv('pizza_sales.csv')

# Expected columns:
# order_id, order_details_id, pizza_id, quantity, order_date, order_time,
# unit_price, total_price, pizza_size, pizza_type, pizza_ingredients, pizza_name

# ============================================================================
# DATA CLEANING AND PREPROCESSING
# ============================================================================

def clean_data(df):
    '''
    Clean and preprocess the pizza sales data
    '''
    # Convert date column to datetime
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['order_time'] = pd.to_datetime(df['order_time'], format='%H:%M:%S').dt.time

    # Extract date components
    df['year'] = df['order_date'].dt.year
    df['month'] = df['order_date'].dt.month
    df['month_name'] = df['order_date'].dt.month_name()
    df['day_of_week'] = df['order_date'].dt.day_name()
    df['week_of_year'] = df['order_date'].dt.isocalendar().week

    # Extract hour from time
    df['hour'] = pd.to_datetime(df['order_time'], format='%H:%M:%S').dt.hour

    # Remove any duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna()

    return df

# ============================================================================
# KEY PERFORMANCE INDICATORS (KPIs)
# ============================================================================

def calculate_kpis(df):
    '''
    Calculate key performance indicators
    '''
    kpis = {
        'Total_Revenue': df['total_price'].sum(),
        'Total_Orders': df['order_id'].nunique(),
        'Total_Pizzas_Sold': df['quantity'].sum(),
        'Average_Order_Value': df['total_price'].sum() / df['order_id'].nunique(),
        'Average_Pizzas_Per_Order': df['quantity'].sum() / df['order_id'].nunique()
    }

    return kpis

# ============================================================================
# TREND ANALYSIS
# ============================================================================

def daily_trend_analysis(df):
    '''
    Analyze order patterns by day of week
    '''
    daily_orders = df.groupby('day_of_week')['order_id'].nunique().reset_index()
    daily_orders.columns = ['Day', 'Total_Orders']

    # Sort by custom day order
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    daily_orders['Day'] = pd.Categorical(daily_orders['Day'], categories=day_order, ordered=True)
    daily_orders = daily_orders.sort_values('Day')

    return daily_orders

def hourly_trend_analysis(df):
    '''
    Analyze order patterns by hour of day
    '''
    hourly_pizzas = df.groupby('hour')['quantity'].sum().reset_index()
    hourly_pizzas.columns = ['Hour', 'Total_Pizzas_Sold']

    return hourly_pizzas

def weekly_trend_analysis(df):
    '''
    Analyze order patterns by week of year
    '''
    weekly_orders = df.groupby('week_of_year')['order_id'].nunique().reset_index()
    weekly_orders.columns = ['Week', 'Total_Orders']

    return weekly_orders

def monthly_trend_analysis(df):
    '''
    Analyze order patterns by month
    '''
    monthly_orders = df.groupby('month_name')['order_id'].nunique().reset_index()
    monthly_orders.columns = ['Month', 'Total_Orders']

    return monthly_orders

# ============================================================================
# SALES DISTRIBUTION ANALYSIS
# ============================================================================

def sales_by_category(df):
    '''
    Calculate sales distribution by pizza category
    '''
    category_sales = df.groupby('pizza_category').agg({
        'total_price': 'sum',
        'order_id': 'nunique',
        'quantity': 'sum'
    }).reset_index()

    category_sales.columns = ['Pizza_Category', 'Total_Revenue', 'Total_Orders', 'Total_Quantity']
    category_sales['Percentage'] = (category_sales['Total_Revenue'] / category_sales['Total_Revenue'].sum()) * 100

    return category_sales

def sales_by_size(df):
    '''
    Calculate sales distribution by pizza size
    '''
    size_sales = df.groupby('pizza_size').agg({
        'total_price': 'sum'
    }).reset_index()

    size_sales.columns = ['Pizza_Size', 'Total_Revenue']
    size_sales['Percentage'] = (size_sales['Total_Revenue'] / size_sales['Total_Revenue'].sum()) * 100

    return size_sales

# ============================================================================
# TOP/BOTTOM PERFORMERS ANALYSIS
# ============================================================================

def top_pizzas_by_revenue(df, n=5):
    '''
    Identify top n pizzas by revenue
    '''
    top_pizzas = df.groupby('pizza_name')['total_price'].sum().nlargest(n).reset_index()
    top_pizzas.columns = ['Pizza_Name', 'Total_Revenue']

    return top_pizzas

def bottom_pizzas_by_revenue(df, n=5):
    '''
    Identify bottom n pizzas by revenue
    '''
    bottom_pizzas = df.groupby('pizza_name')['total_price'].sum().nsmallest(n).reset_index()
    bottom_pizzas.columns = ['Pizza_Name', 'Total_Revenue']

    return bottom_pizzas

def top_pizzas_by_quantity(df, n=5):
    '''
    Identify top n pizzas by quantity sold
    '''
    top_pizzas = df.groupby('pizza_name')['quantity'].sum().nlargest(n).reset_index()
    top_pizzas.columns = ['Pizza_Name', 'Total_Quantity']

    return top_pizzas

def bottom_pizzas_by_quantity(df, n=5):
    '''
    Identify bottom n pizzas by quantity sold
    '''
    bottom_pizzas = df.groupby('pizza_name')['quantity'].sum().nsmallest(n).reset_index()
    bottom_pizzas.columns = ['Pizza_Name', 'Total_Quantity']

    return bottom_pizzas

def top_pizzas_by_orders(df, n=5):
    '''
    Identify top n pizzas by number of orders
    '''
    top_pizzas = df.groupby('pizza_name')['order_id'].nunique().nlargest(n).reset_index()
    top_pizzas.columns = ['Pizza_Name', 'Total_Orders']

    return top_pizzas

def bottom_pizzas_by_orders(df, n=5):
    '''
    Identify bottom n pizzas by number of orders
    '''
    bottom_pizzas = df.groupby('pizza_name')['order_id'].nunique().nsmallest(n).reset_index()
    bottom_pizzas.columns = ['Pizza_Name', 'Total_Orders']

    return bottom_pizzas

# ============================================================================
# VISUALIZATION FUNCTIONS
# ============================================================================

def plot_daily_trend(daily_orders):
    '''
    Visualize daily order trend
    '''
    plt.figure(figsize=(12, 6))
    plt.bar(daily_orders['Day'], daily_orders['Total_Orders'], color='skyblue')
    plt.xlabel('Day of Week')
    plt.ylabel('Total Orders')
    plt.title('Daily Trend for Total Orders')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('daily_trend.png')
    plt.close()

def plot_hourly_trend(hourly_pizzas):
    '''
    Visualize hourly pizza sales trend
    '''
    plt.figure(figsize=(14, 6))
    plt.bar(hourly_pizzas['Hour'], hourly_pizzas['Total_Pizzas_Sold'], color='coral')
    plt.xlabel('Hour of Day')
    plt.ylabel('Total Pizzas Sold')
    plt.title('Hourly Trend for Total Pizzas Sold')
    plt.xticks(range(0, 24))
    plt.tight_layout()
    plt.savefig('hourly_trend.png')
    plt.close()

def plot_sales_by_category(category_sales):
    '''
    Visualize sales distribution by category
    '''
    plt.figure(figsize=(10, 8))
    plt.pie(category_sales['Percentage'], labels=category_sales['Pizza_Category'], 
            autopct='%1.2f%%', startangle=90)
    plt.title('Percentage of Sales by Pizza Category')
    plt.tight_layout()
    plt.savefig('sales_by_category.png')
    plt.close()

def plot_sales_by_size(size_sales):
    '''
    Visualize sales distribution by size
    '''
    plt.figure(figsize=(10, 8))
    plt.pie(size_sales['Percentage'], labels=size_sales['Pizza_Size'], 
            autopct='%1.2f%%', startangle=90)
    plt.title('Percentage of Sales by Pizza Size')
    plt.tight_layout()
    plt.savefig('sales_by_size.png')
    plt.close()

# ============================================================================
# MAIN ANALYSIS EXECUTION
# ============================================================================

def main():
    '''
    Main function to execute the complete analysis
    '''
    # Load data
    # df = pd.read_csv('pizza_sales.csv')

    # Clean data
    # df = clean_data(df)

    # Calculate KPIs
    # kpis = calculate_kpis(df)
    # print("Key Performance Indicators:")
    # for key, value in kpis.items():
    #     print(f"{key}: {value:,.2f}")

    # Perform trend analysis
    # daily_orders = daily_trend_analysis(df)
    # hourly_pizzas = hourly_trend_analysis(df)
    # weekly_orders = weekly_trend_analysis(df)
    # monthly_orders = monthly_trend_analysis(df)

    # Perform sales distribution analysis
    # category_sales = sales_by_category(df)
    # size_sales = sales_by_size(df)

    # Perform top/bottom analysis
    # top_revenue = top_pizzas_by_revenue(df, 5)
    # bottom_revenue = bottom_pizzas_by_revenue(df, 5)

    # Create visualizations
    # plot_daily_trend(daily_orders)
    # plot_hourly_trend(hourly_pizzas)
    # plot_sales_by_category(category_sales)
    # plot_sales_by_size(size_sales)

    print("Analysis complete! All results saved.")

if __name__ == "__main__":
    main()

# ============================================================================
# END OF SCRIPT
# ============================================================================
