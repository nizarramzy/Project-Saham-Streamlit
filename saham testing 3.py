import streamlit as st
import pandas as pd
import numpy as np
import time
from datetime import datetime, timedelta


st.title("Index Data Pengukuran Investasi Saham Pertanian")


st.sidebar.header("Simulation Settings")
initial_price = st.sidebar.slider("Initial Stock Price ($)", 50.0, 200.0, 100.0)
volatility_up = st.sidebar.slider("Max Price Increase (%)", 5.0, 20.0, 10.0)
volatility_down = st.sidebar.slider("Max Price Decrease (%)", -20.0, -5.0, -10.0)


shares_per_lot = 100


investment = st.number_input("💸 Total Investment Amount ($):", min_value=0.0, step=100.0)
lots = st.number_input("📊 Number of Lots:", min_value=1, step=1)
shares_owned = lots * shares_per_lot


initial_investment_per_share = investment / shares_owned if shares_owned > 0 else 0
initial_market_value = initial_investment_per_share * shares_owned

# iki data struktur
price_data = pd.DataFrame(columns=["Month", "Price", "Weather", "Market Condition"])
price = initial_price
price_chart = st.line_chart(price_data.set_index("Month")[["Price"]])

# buat bedain market condition sama musimnya
def simulate_weather():
    return np.random.choice(["Rainy 🌧️", "Hot ☀️"])

def simulate_market_condition():
    return np.random.choice(["Bull Market 🐂", "Bear Market 🐻"])

# progress bar
progress_bar = st.progress(0)

# element buat nampung update data realtime
st.markdown("### 💡 Investment Insights")
col1, col2, col3 = st.columns(3)
with col1:
    highest_value_placeholder = st.empty()
with col2:
    lowest_value_placeholder = st.empty()
with col3:
    current_investment_placeholder = st.empty()


st.markdown("### 📈 Current Market Status")
current_price_box = st.empty()
weather_box = st.empty()
market_condition_box = st.empty()


highest_value = initial_market_value
lowest_value = initial_market_value


start_time = datetime.now()
month = 0

while True:

    progress_bar.progress((month % 12) / 12)


    weather = simulate_weather()
    market_condition = simulate_market_condition()

    if market_condition == "Bull Market 🐂":
        if weather == "Hot ☀️":
            # Bull market 
            price_change = np.random.uniform(volatility_up, volatility_up * 1.5)
        elif weather == "Rainy 🌧️":
            # Bull market 
            price_change = np.random.uniform(volatility_up / 3, volatility_up)
    elif market_condition == "Bear Market 🐻":
        if weather == "Hot ☀️":
            # Bear market 
            price_change = np.random.uniform(-volatility_down, -volatility_down / 4)
        elif weather == "Rainy 🌧️":
            # Bear market 
            price_change = np.random.uniform(-volatility_down * 3, -volatility_down)


    previous_price = price
    price = max(price * (1 + price_change / 100), 0)


    current_market_value = shares_owned * price
    highest_value = max(highest_value, current_market_value)
    lowest_value = min(lowest_value, current_market_value)


    highest_value_placeholder.markdown(f"<div style='background-color:#0e1ad3; padding:10px; border-radius:5px; text-align:center;'>"
                                       f"<strong>📈 Highest Investment Value:</strong> ${highest_value:,.2f}</div>", unsafe_allow_html=True)
    lowest_value_placeholder.markdown(f"<div style='background-color:#d30e0e; padding:10px; border-radius:5px; text-align:center;'>"
                                      f"<strong>📉 Lowest Investment Value:</strong> ${lowest_value:,.2f}</div>", unsafe_allow_html=True)
    current_investment_placeholder.markdown(f"<div style='background-color:#0abb0a; padding:10px; border-radius:5px; text-align:center;'>"
                                            f"<strong>💰 Current Investment Value:</strong> ${current_market_value:,.2f}</div>", unsafe_allow_html=True)


    current_price_box.markdown(f"<div style='background-color:#33343c; padding:10px; border-radius:5px; text-align:center;'>"
                               f"<strong>Current Price:</strong> ${price:.2f}</div>", unsafe_allow_html=True)


    weather_box.markdown(f"<div style='background-color:#33343c; padding:10px; border-radius:5px; text-align:center;'>"
                         f"<strong>Weather Condition:</strong> {weather}</div>", unsafe_allow_html=True)

    market_condition_box.markdown(f"<div style='background-color:{'green' if market_condition == 'Bull Market 🐂' else 'red'}; color:white; padding:10px; border-radius:5px; text-align:center;'>"
                                  f"<strong>Market Condition:</strong> {market_condition}</div>", unsafe_allow_html=True)


    current_month = (start_time + timedelta(days=month * 30)).strftime("%Y-%m")
    new_data = pd.DataFrame({"Month": [current_month], "Price": [price], "Weather": [weather], "Market Condition": [market_condition]})
    price_data = pd.concat([price_data, new_data], ignore_index=True)


    price_chart.add_rows(price_data.set_index("Month")[["Price"]])


    time.sleep(3)


    month += 1
