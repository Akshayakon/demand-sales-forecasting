# Demand & Sales Forecasting

## Project Summary
- **Goal:** forecast monthly sales demand and find which of three models (ARIMA, Prophet, LSTM) predicts best.
- **Data:** 108 months of car sales (1960-1968) from Kaggle.
- **Method:** trained each model on the first 96 months and tested on the last 12. Models were scored with MAE, RMSE and MAPE.
- **Result:** Prophet was most accurate (7.2% average error), ahead of ARIMA (9.9%) and LSTM (13.5%).
- **Takeaway:** use Prophet for monthly planning with strongly seasonal data like this.
- **Extras:** a beginner [Power BI guide](POWERBI_GUIDE.md) for building a dashboard from the results.

Compares ARIMA (seasonal), Prophet and LSTM on monthly sales, using a 12-month holdout.

## Structure
- `data/monthly_sales.csv` - input (Month, Sales), monthly car sales 1960-1968, from [Kaggle](https://www.kaggle.com/datasets/rassiem/monthly-car-sales/data)
- `forecast.py` - load, EDA, train 3 models, compare, plot
- `outputs/` - metrics table and charts
- `POWERBI_GUIDE.md` - beginner guide for a Power BI dashboard
- `requirements.txt`

## Run
    pip install -r requirements.txt
    python forecast.py

## Results (12-month holdout)
| Model | MAE | RMSE | MAPE |
|---|---|---|---|
| Prophet | 1337 | 1749 | 7.2% |
| ARIMA | 1820 | 2334 | 9.9% |
| LSTM | 2433 | 2724 | 13.5% |

Prophet wins; LSTM lacks data (~96 training points).

## Key Findings
- **Seasonality:** sales show an upward trend and a strong 12-month cycle (spring peak, autumn/winter dip), so models that handle seasonality directly do best.
- **Best model:** Prophet (7.2% MAPE), then seasonal ARIMA (9.9%), then LSTM (13.5%).
- **LSTM:** captures the peaks but over-swings; ~96 training points is too few for a neural net.
- **Shared miss:** all models miss the October spike, which is not part of the regular seasonal pattern.
- **Caveat:** results come from one 12-month holdout; rolling-origin validation would make the ranking more reliable.
- **Recommendation:** use Prophet for monthly demand planning of this kind; consider LSTM only with longer or daily data.

![Forecast comparison](outputs/forecast_comparison.png)

## Results Explained Simply
**What we did:** Gave three models 8 years of monthly car sales, hid the last 12 months, and compared each model's forecast to what actually happened.

**The data:** Sales slowly rise over time, with a yearly pattern: high in spring, low in autumn and winter.

**How to read the scores:** MAPE is the average percentage the forecast is off by, and MAE is the average miss in cars per month. Lower is better for both.

| Model | Average miss | In plain words |
|---|---|---|
| Prophet | 7.2% (~1,340 cars/month) | Best. Follows the yearly pattern closely. |
| ARIMA | 9.9% (~1,820 cars/month) | Good. Right shape, but runs a bit low at the peak. |
| LSTM | 13.5% (~2,430 cars/month) | Weakest. Catches the peaks but over-swings. |

- **Why Prophet won:** it is built for data with strong yearly seasonality, which is what this data has.
- **Why LSTM came last:** neural networks need lots of data, and we had only about 96 months to train on.
- **What every model missed:** the unusual October jump, because one-off events don't fit the normal yearly pattern.
- **Caution:** only one 12-month window was tested, so the ranking is a good guide, not proof.

**Bottom line:** for monthly planning with data like this, use Prophet. Its forecasts are off by about 7% on average.
