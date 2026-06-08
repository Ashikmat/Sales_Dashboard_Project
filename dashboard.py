import streamlit as st
import matplotlib.pyplot as plt
from dashboard_input import analysis, chart

st.title("Sales Dashboard")

total_revenue, avg_order_value, best_product, best_region, daily_sales = analysis()
product_sales, region_sales, daily_sales=chart()

st.metric("Total Revenue", total_revenue)
st.metric("Avg Order Value", f"{avg_order_value:.2f}")

st.subheader("Top Products")
st.dataframe(best_product.head(5))

st.subheader("Top Regions")
st.dataframe(best_region.head(5))

st.subheader("Daily Sales")
st.dataframe(daily_sales)

st.subheader("Revenue by Product")
fig1, ax1 = plt.subplots()
product_sales.plot(kind="bar", ax=ax1)
st.pyplot(fig1)

st.subheader("Revenue by Region")
fig2, ax2 = plt.subplots()
region_sales.plot(kind="bar", ax=ax2)
st.pyplot(fig2)

st.subheader("Daily Sales")
fig3, ax3 = plt.subplots()
daily_sales.plot(kind="line", ax=ax3)
ax3.tick_params(axis='x', rotation=45)
st.pyplot(fig3)
