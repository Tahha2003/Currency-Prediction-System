import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error, r2_score
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

# --------------------------
# Helper function to fetch currency data
# --------------------------
def fetch_rate(ticker, start, end):
    df = yf.download(ticker, start=start, end=end, progress=False, auto_adjust=False)
    df = df[['Close']].rename(columns={'Close': ticker.replace('=X', '')})
    return df

# --------------------------
# Streamlit App UI
# --------------------------
st.set_page_config(page_title="Currency Exchange Prediction", layout="wide")
st.title("💱 Currency Exchange Prediction System")
st.markdown("Using **Linear Regression**, **Random Forest**, and **Decision Tree**")

# Date selection
end_date = st.date_input("Select End Date", datetime.today())
start_date = st.date_input("Select Start Date", end_date - timedelta(days=365))

# Fetch data
with st.spinner("Fetching currency data..."):
    df_pkr = fetch_rate('USDPKR=X', start_date, end_date)
    df_eur = fetch_rate('USDEUR=X', start_date, end_date)
    df_cny = fetch_rate('USDCNY=X', start_date, end_date)

# Merge datasets
df = df_pkr.join(df_eur, how='inner').join(df_cny, how='inner')

st.subheader("📊 Historical Data")
st.dataframe(df.tail())

# --------------------------
# Model Training
# --------------------------
target_currency = st.selectbox("Select target currency to predict", df.columns)

# Features = other currencies
X = df.drop(columns=[target_currency]).values
y = df[target_currency].values

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

# Models
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
    "Decision Tree": DecisionTreeRegressor(random_state=42)
}

results = {}
predictions = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    predictions[name] = y_pred
    results[name] = {
        "RMSE": np.sqrt(mean_squared_error(y_test, y_pred)),
        "R²": r2_score(y_test, y_pred)
    }

# --------------------------
# Results
# --------------------------
st.subheader("📈 Model Performance")
results_df = pd.DataFrame(results).T
st.dataframe(results_df)

# Plot predictions
st.subheader("🔮 Predictions vs Actual")
fig, ax = plt.subplots(figsize=(10, 5))

# FIXED: Get the correct test period dates by index position
test_dates = df.index[len(X_train):len(X_train)+len(y_test)]  # This properly aligns dates with test set

ax.plot(test_dates, y_test, label="Actual", color="black")
for name, y_pred in predictions.items():
    ax.plot(test_dates, y_pred, label=name)
ax.set_title(f"Prediction for {target_currency}")
ax.set_xlabel("Date")
ax.set_ylabel("Exchange Rate")
ax.legend()
st.pyplot(fig)

# --------------------------
# Future Prediction
# --------------------------
st.subheader("📅 Future Prediction")
days_ahead = st.slider("Days Ahead to Predict", 1, 30, 7)

future_features = X[-1].reshape(1, -1)
future_preds = {name: model.predict(future_features)[0] for name, model in models.items()}
st.write(f"Predicted {target_currency} in {days_ahead} days:")
st.json(future_preds)