

# Commented out IPython magic to ensure Python compatibility.
# 

# 
 import streamlit as st
 import yfinance as yf
 import pandas as pd
 import numpy as np
 import plotly.graph_objects as go
# 
# # PAGE CONFIGURATION
# st.set_page_config(
#     page_title="Intelligent Stock Analytics",
#     page_icon="📈",
#     layout="wide"
# )
# 
# # TITLE
# st.title("📈 Intelligent Stock Market Analytics")
# st.subheader("Investment Insights and Performance Evaluation")
# st.write("Analyse stock prices, market trends and historical performance.")
# 
# # SIDEBAR
# st.sidebar.header("Stock Selection")
# 
# stock_options = {
#     "Apple": "AAPL",
#     "Microsoft": "MSFT",
#     "TCS": "TCS.NS",
#     "Infosys": "INFY.NS",
#     "Reliance": "RELIANCE.NS",
#     "HDFC Bank": "HDFCBANK.NS",
#     "Wipro": "WIPRO.NS"
# }
# 
# company = st.sidebar.selectbox(
#     "Select Company",
#     list(stock_options.keys())
# )
# 
# symbol = stock_options[company]
# 
# period = st.sidebar.selectbox(
#     "Select Analysis Period",
#     ["6mo", "1y", "2y", "5y"]
# )
# 
# # DATA COLLECTION
# @st.cache_data(ttl=300)
# def get_stock_data(symbol, period):
#     stock = yf.Ticker(symbol)
#     df = stock.history(period=period, auto_adjust=True)
#     return df
# 
# data = get_stock_data(symbol, period)
# 
# if data.empty:
#     st.error("Stock data is unavailable. Please try another stock.")
#     st.stop()
# 
# # DATA PREPROCESSING
# data = data.dropna(subset=["Close"]).copy()
# 
# data["Daily Return"] = data["Close"].pct_change() * 100
# data["MA20"] = data["Close"].rolling(20).mean()
# data["MA50"] = data["Close"].rolling(50).mean()
# 
# data = data.dropna(subset=["Close"])
# 
# # PERFORMANCE CALCULATIONS
# initial_price = float(data["Close"].iloc[0])
# latest_price = float(data["Close"].iloc[-1])
# 
# total_return = (
#     (latest_price - initial_price) / initial_price
# ) * 100
# 
# highest_price = float(data["High"].max())
# lowest_price = float(data["Low"].min())
# 
# volatility = float(
#     data["Daily Return"].std()
# ) if data["Daily Return"].notna().sum() > 1 else 0
# 
# average_price = float(data["Close"].mean())
# 
# # COMPANY DETAILS
# st.markdown("---")
# st.header(f"{company} ({symbol})")
# 
# # KPI CARDS
# c1, c2, c3, c4 = st.columns(4)
# 
# c1.metric(
#     "Latest Price",
#     f"{latest_price:,.2f}"
# )
# 
# c2.metric(
#     "Total Price Return",
#     f"{total_return:.2f}%",
#     delta=f"{total_return:.2f}%"
# )
# 
# c3.metric(
#     "Highest Price",
#     f"{highest_price:,.2f}"
# )
# 
# c4.metric(
#     "Lowest Price",
#     f"{lowest_price:,.2f}"
# )
# 
# # MODULE 3: PRICE VISUALIZATION
# st.markdown("---")
# st.header("Module 3: Stock Market Visualization")
# 
# fig = go.Figure()
# 
# fig.add_trace(go.Scatter(
#     x=data.index,
#     y=data["Close"],
#     name="Closing Price",
#     mode="lines"
# ))
# 
# fig.add_trace(go.Scatter(
#     x=data.index,
#     y=data["MA20"],
#     name="20-Day Moving Average",
#     mode="lines"
# ))
# 
# fig.add_trace(go.Scatter(
#     x=data.index,
#     y=data["MA50"],
#     name="50-Day Moving Average",
#     mode="lines"
# ))
# 
# fig.update_layout(
#     title="Historical Stock Price Analysis",
#     xaxis_title="Date",
#     yaxis_title="Price",
#     template="plotly_dark",
#     hovermode="x unified"
# )
# 
# st.plotly_chart(fig, use_container_width=True)
# 
# # DAILY RETURNS
# st.subheader("Daily Returns Analysis")
# 
# return_fig = go.Figure()
# 
# return_fig.add_trace(go.Bar(
#     x=data.index,
#     y=data["Daily Return"],
#     name="Daily Return"
# ))
# 
# return_fig.update_layout(
#     title="Daily Stock Returns",
#     xaxis_title="Date",
#     yaxis_title="Return (%)",
#     template="plotly_dark"
# )
# 
# st.plotly_chart(return_fig, use_container_width=True)
# 
# # MODULE 4: INVESTMENT INSIGHTS
# st.markdown("---")
# st.header("Module 4: Investment Insights")
# 
# a, b, c = st.columns(3)
# 
# a.metric("Average Price", f"{average_price:,.2f}")
# b.metric("Daily Volatility", f"{volatility:.2f}%")
# c.metric("Total Records", len(data))
# 
# if total_return > 0:
#     st.success("Historical Insight: The stock price increased during the selected period.")
# elif total_return < 0:
#     st.warning("Historical Insight: The stock price decreased during the selected period.")
# else:
#     st.info("Historical Insight: The stock price remained unchanged.")
# 
# st.write(
#     "These insights are based on historical data and do not predict "
#     "future stock performance."
# )
# 
# # MODULE 4: STOCK COMPARISON
# st.markdown("---")
# st.header("Stock Performance Comparison")
# 
# comparison_options = {
#     "TCS": "TCS.NS",
#     "Infosys": "INFY.NS",
#     "Reliance": "RELIANCE.NS",
#     "HDFC Bank": "HDFCBANK.NS",
#     "Wipro": "WIPRO.NS",
#     "Apple": "AAPL",
#     "Microsoft": "MSFT"
# }
# 
# selected_companies = st.multiselect(
#     "Choose stocks to compare",
#     list(comparison_options.keys()),
#     default=["TCS", "Infosys", "Reliance"]
# )
# 
# comparison_results = []
# 
# for name in selected_companies:
#     ticker = comparison_options[name]
# 
#     try:
#         df = yf.Ticker(ticker).history(
#             period=period,
#             auto_adjust=True
#         )
# 
#         if not df.empty:
#             prices = df["Close"].dropna()
# 
#             if len(prices) >= 2 and prices.iloc[0] != 0:
#                 result = (
#                     (prices.iloc[-1] - prices.iloc[0])
#                     / prices.iloc[0]
#                 ) * 100
# 
#                 comparison_results.append({
#                     "Company": name,
#                     "Return (%)": round(float(result), 2)
#                 })
# 
#     except Exception:
#         continue
# 
# if comparison_results:
#     comparison_df = pd.DataFrame(comparison_results)
# 
#     st.dataframe(
#         comparison_df,
#         use_container_width=True,
#         hide_index=True
#     )
# 
#     comparison_fig = go.Figure()
# 
#     comparison_fig.add_trace(go.Bar(
#         x=comparison_df["Company"],
#         y=comparison_df["Return (%)"],
#         text=comparison_df["Return (%)"].astype(str) + "%",
#         textposition="auto"
#     ))
# 
#     comparison_fig.update_layout(
#         title="Historical Stock Performance Comparison",
#         xaxis_title="Company",
#         yaxis_title="Return (%)",
#         template="plotly_dark"
#     )
# 
#     st.plotly_chart(
#         comparison_fig,
#         use_container_width=True
#     )
# else:
#     st.info("Select companies to view their comparison.")
# 
# # DATA TABLE
# st.markdown("---")
# st.header("Historical Stock Data")
# 
# st.dataframe(
#     data.tail(20),
#     use_container_width=True
# )
# 
# # DOWNLOAD REPORT
# csv = data.to_csv().encode("utf-8")
# 
# st.download_button(
#     label="Download Stock Analysis CSV",
#     data=csv,
#     file_name=f"{symbol}_stock_analysis.csv",
#     mime="text/csv"
# )
# 
# st.markdown("---")
# st.caption(
#     "Intelligent Stock Market Analytics and Investment Insights Platform | "
#     "DSA0605 - Data Handling and Visualization"
# )
#

# Commented out IPython magic to ensure Python compatibility.
# %%writefile requirements.txt
# streamlit
# yfinance
# pandas
# numpy
# plotly
