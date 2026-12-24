---
name: excel-kpi
description: Calculate and validate business KPIs using Excel MCP tools.
version: 1.0.0
author: Hermes Excel Analyst
---

# Excel KPI Analysis

## When to Use
- Calculate business and financial KPIs.
- Analyze sales, revenue, expenses, profit, and growth.
- Create KPI summary worksheets.

## Workflow
1. Identify the business objective.
2. Inspect workbook structure using describe_workbook.
3. Read source data using read_range.
4. Validate required columns and data quality.
5. Select relevant KPIs based on available data.
6. Create a KPI worksheet in the output workbook.
7. Calculate KPIs using Excel formulas.
8. Apply appropriate number formatting.
9. Read calculated results and verify accuracy.
10. Report findings and limitations.

## Supported KPIs
- Total Revenue
- Total Expenses
- Net Profit
- Profit Margin
- Revenue Growth Rate
- Average Revenue
- Total Orders
- Average Order Value
- Target Achievement Rate
- Variance Analysis

## Execution Rules
- Use Excel MCP as the primary execution tool.
- Use formulas instead of hardcoded calculated values.
- Preserve original input files.
- Write results only to output workbooks.
- Use batch writes whenever possible.
- Never invent missing data.
- Handle division by zero safely.
- Follow saved user formatting preferences.
- Verify all results before reporting success.
- Do not overwrite existing files without approval.
- Report unsupported calculations honestly.
