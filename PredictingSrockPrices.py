
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 1. Load dataset
df = pd.read_csv("StockPriceDataset.csv", parse_dates=["Date"])

# 2. Sort by Date (important for time series)
df = df.sort_values("Date")

# 3. Feature Selection (using Open, High, Low, Volume as predictors)
X = df[["Open", "High", "Low", "Volume"]]
y = df["Close"]

# 4. Train-test split (last 20% as test set to simulate future prediction)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# 5. Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# 6. Predictions
y_pred = model.predict(X_test)

# 7. Evaluation
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Mean Squared Error:", mse)
print("R2 Score:", r2)

# 8. Visualization - Actual vs Predicted
plt.figure(figsize=(12,6))
plt.plot(df["Date"].iloc[-len(y_test):], y_test.values, label="Actual Prices", color="blue")
plt.plot(df["Date"].iloc[-len(y_test):], y_pred, label="Predicted Prices", color="red", linestyle="dashed")
plt.xlabel("Date")
plt.ylabel("Stock Closing Price")
plt.title("Actual vs Predicted Stock Prices")
plt.legend()
plt.show()







