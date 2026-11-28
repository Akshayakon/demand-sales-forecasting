"""Demand forecasting: ARIMA vs Prophet vs LSTM on monthly sales (last 12 months held out)."""
import logging, numpy as np, pandas as pd, torch, torch.nn as nn, matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.seasonal import seasonal_decompose
from prophet import Prophet
logging.getLogger("cmdstanpy").setLevel(logging.ERROR)

# 1-3. Load, profile, clean
df = pd.read_csv("data/monthly_sales.csv", parse_dates=["Month"]).drop_duplicates("Month").set_index("Month")
s = df["Sales"].asfreq("MS").interpolate()
print(s.describe().round(0), "\nmissing:", df["Sales"].isna().sum())

# 4. EDA: trend + seasonality
seasonal_decompose(s, period=12).plot(); plt.tight_layout(); plt.savefig("outputs/eda_decomposition.png"); plt.close()

H = 12
train, test = s[:-H], s[-H:]

# 5a. ARIMA (seasonal, SARIMA)
arima = SARIMAX(train, order=(1, 1, 1), seasonal_order=(1, 1, 1, 12)).fit(disp=False).forecast(H)

# 5b. Prophet
m = Prophet(yearly_seasonality=True, weekly_seasonality=False, daily_seasonality=False)
m.fit(train.reset_index().rename(columns={"Month": "ds", "Sales": "y"}))
prophet = m.predict(m.make_future_dataframe(H, freq="MS")).set_index("ds")["yhat"][-H:]

# 5c. LSTM (scaled, 12-month window, recursive forecast)
torch.manual_seed(0)
mu, sd = train.mean(), train.std()
x = ((train - mu) / sd).values.astype("float32")
X = np.stack([x[i:i + 12] for i in range(len(x) - 12)])[..., None]
y = x[12:][:, None]
class Net(nn.Module):
    def __init__(s): super().__init__(); s.l = nn.LSTM(1, 32, batch_first=True); s.o = nn.Linear(32, 1)
    def forward(s, t): return s.o(s.l(t)[0][:, -1])
net, opt = Net(), None
opt = torch.optim.Adam(net.parameters(), 0.01)
Xt, yt = torch.tensor(X), torch.tensor(y)
for _ in range(300):
    opt.zero_grad(); nn.functional.mse_loss(net(Xt), yt).backward(); opt.step()
win, out = list(x[-12:]), []
with torch.no_grad():
    for _ in range(H):
        p = net(torch.tensor(win[-12:], dtype=torch.float32).view(1, 12, 1)).item()
        out.append(p); win.append(p)
lstm = pd.Series(np.array(out) * sd + mu, index=test.index)

# 6-7. Compare
preds = {"ARIMA": arima, "Prophet": prophet, "LSTM": lstm}
rows = []
for k, p in preds.items():
    p = pd.Series(np.asarray(p), index=test.index)
    rows.append({"model": k, "MAE": (p - test).abs().mean(), "RMSE": ((p - test) ** 2).mean() ** .5,
                 "MAPE_%": ((p - test).abs() / test).mean() * 100})
res = pd.DataFrame(rows).set_index("model").round(1).sort_values("MAPE_%")
print(res); res.to_csv("outputs/model_comparison.csv")

# 8. Visualize
plt.figure(figsize=(11, 5)); plt.plot(s[-36:], label="Actual", color="k")
for k, p in preds.items(): plt.plot(test.index, np.asarray(p), "--", label=k)
plt.axvline(test.index[0], color="grey", ls=":"); plt.legend(); plt.title("12-month holdout forecast")
plt.tight_layout(); plt.savefig("outputs/forecast_comparison.png")

# 9. Export forecasts for Power BI
out = pd.DataFrame({"Month": test.index, "Actual": test.values, **{k: np.asarray(p) for k, p in preds.items()}})
out.round(0).to_csv("outputs/forecasts.csv", index=False)
