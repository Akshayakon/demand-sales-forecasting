# Power BI Guide (Beginners)

Build a simple dashboard from this project's results. Power BI Desktop is free (Windows): https://powerbi.microsoft.com/desktop

## Files to use
- `data/monthly_sales.csv` - full sales history (Month, Sales)
- `outputs/forecasts.csv` - 12 held-out months: Actual, ARIMA, Prophet, LSTM
- `outputs/model_comparison.csv` - MAE, RMSE, MAPE per model

## Before you start
Install Power BI Desktop. Run `python forecast.py` once so `outputs/forecasts.csv` exists.

## Step 1 - Load the three files
1. Open Power BI Desktop > **Get data > Text/CSV**.
2. Select `data/monthly_sales.csv` > **Transform Data**.
3. Make sure the Month column shows a calendar icon (Date). If it shows ABC, click the icon and choose **Date**. Sales should be a number type.
4. Click **Close & Apply**.
5. Repeat for `outputs/forecasts.csv` (Month must also be Date) and `outputs/model_comparison.csv`.

The **Data** pane on the right now lists three tables.

## Step 2 - Chart 1: Sales history
1. Click an empty spot on the canvas, then click the **Line chart** icon in the Visualizations pane.
2. From `monthly_sales`, drag **Month** to **X-axis** and **Sales** to **Y-axis**.
3. In X-axis, click the arrow next to Month and choose **Month** instead of *Date Hierarchy* (stops it splitting into year/quarter).
4. Format pane (paint roller) > **Title** > "Monthly Sales 1960-1968".

You should see the upward trend and the yearly waves.

## Step 3 - Chart 2: Forecast vs actual
1. Add another **Line chart**.
2. From `forecasts`, drag **Month** to X-axis, and **Actual**, **ARIMA**, **Prophet**, **LSTM** into Y-axis.
3. Title: "Forecast vs Actual (last 12 months)".

The Actual line should sit closest to Prophet.

## Step 4 - Chart 3: Model accuracy
1. Add a **Clustered bar chart**.
2. From `model_comparison`, drag **model** to Y-axis and **MAPE_%** to X-axis.
3. Turn on **Data labels** (Format pane > Visual > Data labels).
4. Title: "Model Error (MAPE %), lower is better".

## Step 5 - Headline card
1. Add a **Card** visual.
2. Drag **MAPE_%** from `model_comparison` into Fields.
3. Click the arrow beside the field > **Minimum**.
4. Title: "Best model error (MAPE %)". It should show 7.2.

## Step 6 - Add a filter
1. Add a **Slicer** visual.
2. Drag **Month** from `monthly_sales` into it. A date slider appears.
3. Drag its handles to zoom into a period. It only affects the history chart, because only that chart uses the same table.

## Step 7 - Arrange the layout
```
[ Card ]  [ Slicer ]
[   Sales history (wide)   ]
[ Forecast vs actual ] [ Model error bars ]
```
- Set a light background: Format pane > **Page > Canvas background**.
- Add a heading: **Insert > Text box** > "Demand Forecasting: ARIMA vs Prophet vs LSTM".

## Step 8 - Save and share
- **File > Save** as `forecast_dashboard.pbix` in the project folder.
- **File > Export > Export to PDF** for a shareable copy.
- Sharing online needs Power BI Service (free work/school account).

## Step 9 - Update later
Re-run `python forecast.py`, then click **Home > Refresh**. Do not move the CSV files, or refresh will fail.

## Common problems
| Problem | Fix |
|---|---|
| Month shows as text or a year/quarter hierarchy | Set type to Date; use the Month field, not Date Hierarchy |
| Lines look flat | Format > Y-axis > turn off **Start at zero** |
| Blank chart or wrong numbers | Transform Data > check column types |
| Refresh fails | A CSV was moved; fix the path in **Transform Data > Data source settings** |
