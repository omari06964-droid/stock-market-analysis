import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.set_page_config(page_title="Stock Market Analysis", layout="wide")
st.title("📈 Stock Market Analysis System")

# Input
symbol = st.text_input("Enter Stock Symbol (e.g. AAPL, TSLA, AMZN)", value="AAPL").upper()

period = st.selectbox("Select Time Period", ["7d", "1mo", "3mo", "6mo", "1y"])

if symbol:
    try:
        stock = yf.Ticker(symbol)
        info = stock.info
        hist = stock.history(period=period)

        if hist.empty:
            st.error("Invalid stock symbol or no data available. Please try again.")
        else:
            # Stock Info
            st.subheader(f"{info.get('longName', symbol)} — {symbol}")

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Current Price", f"${info.get('currentPrice', 'N/A')}")
            col2.metric("Market Cap", f"${info.get('marketCap', 0):,}")
            col3.metric("52W High", f"${info.get('fiftyTwoWeekHigh', 'N/A')}")
            col4.metric("52W Low", f"${info.get('fiftyTwoWeekLow', 'N/A')}")

            st.divider()

            # Chart
            st.subheader("Price Trend")
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=hist.index,
                y=hist['Close'],
                mode='lines',
                name='Close Price',
                line=dict(color='#00b4d8', width=2)
            ))
            fig.update_layout(
                xaxis_title="Date",
                yaxis_title="Price (USD)",
                hovermode="x unified",
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
            )
            st.plotly_chart(fig, use_container_width=True)

            st.divider()

            # Historical Data Table
            st.subheader("Historical Data")
            hist_display = hist[['Open', 'High', 'Low', 'Close', 'Volume']].round(2)
            hist_display.index = hist_display.index.strftime('%Y-%m-%d')
            st.dataframe(hist_display, use_container_width=True)

    except Exception as e:
        st.error(f"Something went wrong: {e}")

