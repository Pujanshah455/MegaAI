# AI Stock Price Prediction / stock_predictor.py

import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import timedelta

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

import ta  # technical analysis
import plotly.graph_objects as go

# Optional: LSTM support (only if TensorFlow installed)
try:
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense, Dropout
    LSTM_AVAILABLE = True
except Exception:
    LSTM_AVAILABLE = False


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

TICKERS = {
    # Indian Stocks
    "Reliance Industries": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "State Bank of India": "SBIN.NS",
    "Axis Bank": "AXISBANK.NS",
    "Bajaj Finance": "BAJFINANCE.NS",
    "Hindustan Unilever": "HINDUNILVR.NS",
    "ITC Ltd": "ITC.NS",
    
    # US Tech Stocks
    "Apple Inc": "AAPL",
    "Microsoft Corp": "MSFT",
    "Google (Alphabet)": "GOOGL",
    "Amazon.com": "AMZN",
    "Tesla Inc": "TSLA",
    "NVIDIA Corp": "NVDA",
    "Meta Platforms": "META",
    "Netflix Inc": "NFLX",
    
    # Other Popular Stocks
    "Walmart Inc": "WMT",
    "Johnson & Johnson": "JNJ",
    "Visa Inc": "V",
    "Mastercard Inc": "MA",
}

PERIOD_MAP = {
    "6 Months": "6mo",
    "1 Year": "1y",
    "2 Years": "2y",
    "5 Years": "5y",
}


def load_stock_data(symbol: str, period: str) -> pd.DataFrame:
    stock = yf.Ticker(symbol)
    df = stock.history(period=period)
    df = df.dropna()
    return df


def add_technical_indicators(df: pd.DataFrame, include_volume: bool = True) -> pd.DataFrame:
    d = df.copy()
    d["MA20"] = ta.trend.sma_indicator(d["Close"], window=20)
    d["MA50"] = ta.trend.sma_indicator(d["Close"], window=50)
    d["RSI"] = ta.momentum.rsi(d["Close"], window=14)
    d["MACD"] = ta.trend.macd_diff(d["Close"])
    if include_volume:
        d["Volume_MA20"] = ta.trend.sma_indicator(d["Volume"], window=20)
    d = d.dropna()
    return d


def evaluate(actual, predicted):
    if len(actual) == 0 or len(predicted) == 0:
        return {"MSE": np.nan, "RMSE": np.nan, "MAE": np.nan, "R2": np.nan}
    mse = mean_squared_error(actual, predicted)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(actual, predicted)
    r2 = r2_score(actual, predicted)
    return {"MSE": mse, "RMSE": rmse, "MAE": mae, "R2": r2}


def train_linear(df: pd.DataFrame, horizon: int):
    close = df["Close"].values
    X = np.arange(len(close)).reshape(-1, 1)
    y = close
    split = int(0.8 * len(X))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    model = LinearRegression()
    model.fit(X_train, y_train)

    test_pred = model.predict(X_test) if len(X_test) > 0 else np.array([])
    metrics = evaluate(y_test, test_pred)

    future_X = np.arange(len(close), len(close) + horizon).reshape(-1, 1)
    future_pred = model.predict(future_X)

    return model, future_pred, metrics


def train_rf(df: pd.DataFrame, horizon: int):
    close = df["Close"]
    features = pd.DataFrame({
        "Close": close,
        "lag1": close.shift(1),
        "lag2": close.shift(2),
        "lag3": close.shift(3),
        "ma5": close.rolling(5).mean(),
        "ma10": close.rolling(10).mean(),
        "returns": close.pct_change(),
    })
    features = features.dropna()
    if features.empty:
        return None, np.array([]), {"MSE": np.nan, "RMSE": np.nan, "MAE": np.nan, "R2": np.nan}

    X = features.drop("Close", axis=1)
    y = features["Close"]
    split = int(0.8 * len(X))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    test_pred = model.predict(X_test) if len(X_test) > 0 else np.array([])
    metrics = evaluate(y_test, test_pred)

    # simple iterative future prediction
    last_feats = X.iloc[-1:].copy()
    preds = []
    last_price = float(y.iloc[-1])
    for _ in range(horizon):
        p = float(model.predict(last_feats)[0])
        preds.append(p)
        # update lags and moving averages
        last_feats["lag3"] = last_feats["lag2"]
        last_feats["lag2"] = last_feats["lag1"]
        last_feats["lag1"] = p
        last_feats["ma5"] = (last_feats["ma5"] * 4 + p) / 5
        last_feats["ma10"] = (last_feats["ma10"] * 9 + p) / 10
        last_feats["returns"] = (p - last_price) / max(last_price, 1e-8)
        last_price = p

    return model, np.array(preds), metrics


def prepare_lstm_data(series: pd.Series, look_back: int = 60):
    from sklearn.preprocessing import MinMaxScaler

    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled = scaler.fit_transform(series.values.reshape(-1, 1))

    X, y = [], []
    for i in range(look_back, len(scaled)):
        X.append(scaled[i - look_back:i, 0])
        y.append(scaled[i, 0])
    X, y = np.array(X), np.array(y)
    return X, y, scaler


def train_lstm(df: pd.DataFrame, horizon: int):
    if not LSTM_AVAILABLE:
        return None, np.array([]), {"MSE": np.nan, "RMSE": np.nan, "MAE": np.nan, "R2": np.nan}

    close = df["Close"]
    X, y, scaler = prepare_lstm_data(close, look_back=60)
    if X.size == 0:
        return None, np.array([]), {"MSE": np.nan, "RMSE": np.nan, "MAE": np.nan, "R2": np.nan}

    X = X.reshape((X.shape[0], X.shape[1], 1))
    split = int(0.8 * len(X))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    model = Sequential([
        LSTM(64, return_sequences=True, input_shape=(X_train.shape[1], 1)),
        Dropout(0.2),
        LSTM(64),
        Dropout(0.2),
        Dense(32),
        Dense(1),
    ])
    model.compile(optimizer="adam", loss="mse")
    model.fit(X_train, y_train, epochs=20, batch_size=32, verbose=0)

    if X_test.size > 0:
        test_pred = model.predict(X_test, verbose=0)
        test_pred = scaler.inverse_transform(test_pred).flatten()
        y_test_true = scaler.inverse_transform(y_test.reshape(-1, 1)).flatten()
        metrics = evaluate(y_test_true, test_pred)
    else:
        metrics = {"MSE": np.nan, "RMSE": np.nan, "MAE": np.nan, "R2": np.nan}

    # future predictions (auto-regressive)
    last_seq = X[-1:]
    preds_scaled = []
    for _ in range(horizon):
        p = model.predict(last_seq, verbose=0)[0, 0]
        preds_scaled.append(p)
        last_seq = np.append(last_seq[:, 1:, :], [[[p]]], axis=1)

    preds = scaler.inverse_transform(np.array(preds_scaled).reshape(-1, 1)).flatten()
    return model, preds, metrics


# ---------------------------------------------------------
# MAIN STREAMLIT APP
# ---------------------------------------------------------

def main():
    # Set page to wide layout to use full screen width
    st.set_page_config(layout="wide")
    st.markdown("## 😎 AI Stock Price Predictor")
    st.caption("Advanced Machine Learning Models for Stock Market Prediction")

    # ---------------- Layout: left config, right charts ----------------
    col_config, col_display = st.columns([2, 3])

    with col_config:
        st.markdown("### 🎯 Configuration")

        stock_name = st.selectbox("Select Stock", list(TICKERS.keys()))
        period_label = st.selectbox("Historical Data Period", list(PERIOD_MAP.keys()), index=1)
        prediction_days = st.slider("Prediction Days", min_value=5, max_value=90, value=30, step=5)

        model_name = st.selectbox(
            "ML Model",
            ["Linear Regression", "Random Forest", "LSTM Neural Network"],
            index=0,
        )

        st.markdown("### ⚙️ Advanced Options")
        include_ta = st.checkbox("Include Technical Indicators", value=True)
        include_volume = st.checkbox("Include Volume Data in Indicators", value=True)

        run_btn = st.button("🚀 Run Prediction")

    with col_display:
        # load data
        symbol = TICKERS[stock_name]
        period = PERIOD_MAP[period_label]
        with st.spinner("Downloading stock data..."):
            df = load_stock_data(symbol, period)

        if df.empty:
            st.error("No data loaded for this stock/period.")
            return

        st.markdown(f"#### Current Price: ₹{df['Close'].iloc[-1]:,.2f}")
        last_close = df["Close"].iloc[-2] if len(df) > 1 else df["Close"].iloc[-1]
        change = df["Close"].iloc[-1] - last_close
        change_pct = (change / last_close * 100) if last_close != 0 else 0.0

        c1, c2, c3 = st.columns(3)
        c1.metric("Current Price", f"₹{df['Close'].iloc[-1]:,.2f}")
        c2.metric("Daily Change", f"₹{change:,.2f}")
        c3.metric("Change %", f"{change_pct:.2f}%")

        # add technical indicators for visualization if chosen
        if include_ta:
            df_ta = add_technical_indicators(df, include_volume=include_volume)
        else:
            df_ta = df.copy()

        # ---------------- Historical Chart ----------------
        st.markdown("### 📊 Historical Data Analysis")

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close Price"))

        if include_ta:
            fig.add_trace(go.Scatter(x=df_ta.index, y=df_ta["MA20"], name="MA 20"))
            fig.add_trace(go.Scatter(x=df_ta.index, y=df_ta["MA50"], name="MA 50"))
            fig.add_trace(go.Bar(x=df_ta.index, y=df_ta["Volume"], name="Volume", opacity=0.2))
        fig.update_layout(height=450, xaxis_title="Date", yaxis_title="Price (₹)")
        st.plotly_chart(fig, use_container_width=True)

        # ---------------- Prediction ----------------
        if run_btn:
            st.markdown("### 🔮 Future Price Prediction")

            if model_name == "Linear Regression":
                model, future_pred, metrics = train_linear(df_ta, prediction_days)
            elif model_name == "Random Forest":
                model, future_pred, metrics = train_rf(df_ta, prediction_days)
            else:  # LSTM
                if not LSTM_AVAILABLE:
                    st.error("TensorFlow is not installed. Install it to use LSTM model.")
                    return
                model, future_pred, metrics = train_lstm(df_ta, prediction_days)

            if future_pred.size == 0:
                st.warning("Not enough data to train the selected model.")
                return

            # build future date index
            last_date = df.index[-1]
            future_dates = pd.date_range(start=last_date + timedelta(days=1),
                                         periods=prediction_days, freq="D")

            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Historical"))
            fig2.add_trace(go.Scatter(x=future_dates, y=future_pred,
                                      name="Predicted", line=dict(dash="dash")))
            fig2.update_layout(height=450, xaxis_title="Date", yaxis_title="Price (₹)")
            st.plotly_chart(fig2, use_container_width=True)

            # ===================== RESULT SUMMARY =====================
            st.markdown("### 📌 Prediction Summary")

            pred_next = future_pred[0]
            pred_avg = np.mean(future_pred)
            pred_min = np.min(future_pred)
            pred_max = np.max(future_pred)

            colx1, colx2, colx3, colx4 = st.columns(4)
            colx1.metric("Next Day Price", f"₹{pred_next:,.2f}")
            colx2.metric("Average Forecast", f"₹{pred_avg:,.2f}")
            colx3.metric("Min Forecast", f"₹{pred_min:,.2f}")
            colx4.metric("Max Forecast", f"₹{pred_max:,.2f}")

            # Trend direction vs latest close
            if pred_next > df["Close"].iloc[-1]:
                st.success("📈 Upward Trend Expected")
            else:
                st.error("📉 Downward Trend Expected")

            st.markdown("### 🧪 Model Evaluation (on historical test data)")
            st.write(
                f"**MSE:** {metrics['MSE']:.4f} | "
                f"**RMSE:** {metrics['RMSE']:.4f} | "
                f"**MAE:** {metrics['MAE']:.4f} | "
                f"**R²:** {metrics['R2']:.4f}"
            )
            st.caption(
                "Evaluation is based on a hold-out portion of historical data; "
                "future performance is not guaranteed."
            )


# For standalone run (optional)
if __name__ == "__main__":
    main()
