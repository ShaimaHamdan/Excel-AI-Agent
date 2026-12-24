---
name: excel-forecasting
description: Analyze historical data and forecast future values using Excel formulas and MCP tools.
version: 1.0.0
author: Hermes Excel Analyst
---

# Excel Forecasting

## When to Use
- Forecast future sales and revenue.
- Forecast expenses and demand.
- Analyze historical trends.
- Compare actual and forecast values.

## Workflow
1. Identify the forecasting objective and horizon.
2. Inspect workbook structure using describe_workbook.
3. Read historical data using read_range.
4. Validate dates, numeric values, and missing data.
5. Identify trends and potential seasonality.
6. Select an appropriate forecasting method.
7. Create a Forecast worksheet in the output workbook.
8. Populate historical and future periods.
9. Populate all time indices including future periods.
10. Link historical values using Excel formulas.
11. Calculate future values using forecasting formulas.
12. Validate forecast results and formula references.
13. Create an actual versus forecast line chart.
14. Report findings, assumptions, and limitations.

## Forecasting Methods
- Linear Regression using FORECAST.LINEAR.
- Moving Average.
- Weighted Moving Average.
- Exponential Smoothing when supported.
- Historical Growth Rate.

## Evaluation Metrics
- Mean Absolute Error - MAE.
- Root Mean Squared Error - RMSE.
- Mean Absolute Percentage Error - MAPE.

## Execution Rules
- Use Excel MCP as the primary execution tool.
- Use Excel formulas instead of hardcoded predictions.
- Preserve original input files.
- Write results only to output workbooks.
- Never invent historical data.
- Keep actual and forecast values separate.
- Never leave future time indices empty.
- Validate all source ranges before forecasting.
- Avoid using future data during model evaluation.
- Evaluate accuracy on held-out historical data when sufficient.
- Do not report accuracy when actual values are unavailable.
- Handle missing values and division by zero safely.
- Specify the at parameter when creating embedded charts.
- Use either source or series for chart creation.
- Verify forecast values and chart existence.
- Clearly communicate forecasting uncertainty.
- Report unsupported formulas honestly.
- Do not overwrite existing files without approval.
