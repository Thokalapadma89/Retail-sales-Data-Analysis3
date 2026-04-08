import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Title
st.title("Retail Sales Data Analysis")

# Load dataset
data = pd.read_csv("retail_sales.csv")
st.write(data.columns)
# Clean data
data = data.dropna()
data['Date'] = pd.to_datetime(data['Date'])
data['Total_Sales'] = data['Quantity'] * data['Price']

# Show data
st.write("Dataset Preview")
st.write(data.head())

# Sales trend
st.write("Sales Trend Over Time")
fig, ax = plt.subplots()
ax.plot(data['Date'], data['Total_Sales'])
ax.set_xlabel("Date")
ax.set_ylabel("Sales")
st.pyplot(fig)

# Top products
top_products = data.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
st.write("Top Selling Products")
st.write(top_products.head())

# Category sales
category_sales = data.groupby('Category')['Total_Sales'].sum()
st.write("Sales by Category")
st.write(category_sales)