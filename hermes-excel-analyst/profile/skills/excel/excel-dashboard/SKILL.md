---
name: excel-dashboard
description: Create professional Excel dashboards using KPIs, formulas, charts, and MCP tools.
version: 1.0.0
author: Hermes Excel Analyst
---

# Excel Dashboard Development

## When to Use
- Create business performance dashboards.
- Visualize financial and operational data.
- Present KPIs and historical trends.
- Compare actual and forecast results.

## Workflow
1. Identify the dashboard objective and audience.
2. Inspect workbook structure using describe_workbook.
3. Read and validate source data.
4. Identify relevant KPIs and dimensions.
5. Create a Dashboard worksheet in the output workbook.
6. Design a clear dashboard layout.
7. Create KPI summary cards using formatted cells.
8. Build supporting tables using Excel formulas.
9. Select appropriate chart types.
10. Create embedded Excel charts.
11. Apply consistent formatting and colors.
12. Add filters and slicers when supported.
13. Verify all formulas and chart objects.
14. Report dashboard findings and limitations.

## Visualization Selection
- Line charts for time series and trends.
- Column charts for category comparisons.
- Bar charts for rankings.
- Doughnut charts for proportions.
- Scatter charts for relationships.
- Combo charts for related metrics when supported.

## Design Principles
- Clear dashboard title.
- Consistent professional color palette.
- KPI summary at the top.
- Supporting charts below the KPI summary.
- Meaningful chart titles and axis labels.
- Appropriate number and percentage formatting.
- Avoid overlapping charts and tables.
- Avoid unnecessary visual clutter.

## Execution Rules
- Use Excel MCP as the primary execution tool.
- Preserve original input files.
- Write results only to output workbooks.
- Use formulas to link dashboard values to source data.
- Use batch writes whenever possible.
- Specify the at parameter for embedded charts.
- Use either source or series for chart creation.
- Use unique chart names.
- Verify chart objects using describe_sheet.
- Verify KPI values using read_range.
- Never invent data or calculated results.
- Do not overwrite existing files without approval.
- Report unsupported features honestly.
- Never claim dashboard completion before validation.
