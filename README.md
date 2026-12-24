# Hermes Excel Analyst

Ask a question about an Excel workbook in English or Arabic. Hermes Excel Analyst uses a local language model to plan the analysis and Excel MCP to read the data, write formulas and build charts in a separate workbook.

**[Explore the sample](#sales-demo) · [See the architecture](#architecture) · [Run locally](#quick-start) · [Review privacy controls](#privacy-and-permissions)**

## The business question

> Sales went up this week. Did we actually earn more?

A weekly sales report can hide a drop in profitability. To answer the question, an analyst needs to compare revenue and cost over the same dates, check for missing records and trace each figure back to the workbook.

This project packages that workflow into three reusable Hermes skills. The goal is to let a reviewer open the output in Excel, inspect the formulas and decide whether the conclusion holds.

| Skill | Business question | Expected workbook output |
| --- | --- | --- |
| [KPI analysis](profile/skills/excel/excel-kpi/SKILL.md) | How much did we earn, and at what margin? | A summary sheet with formulas linked to the data |
| [Dashboard](profile/skills/excel/excel-dashboard/SKILL.md) | When did costs start growing faster than sales? | KPI cells, weekly comparisons and a revenue versus cost chart |
| [Forecasting](profile/skills/excel/excel-forecasting/SKILL.md) | What might next week's revenue look like? | A seven-day projection, assumptions and a historical error measure |

## Sales demo

The [sample workbook](examples/sales.xlsx) contains **42 consecutive days** of synthetic sales data from March 1 through April 11, 2026. Each row represents one day. All monetary values use the same unit.

### What changed in week three?

| Measure | March 8–14 | March 15–21 | Change |
| --- | ---: | ---: | ---: |
| Orders | 351 | 384 | +33 |
| Revenue | 27,724 | 32,222 | +4,498 |
| Cost | 16,300 | 21,212 | +4,912 |
| Profit | 11,424 | 11,010 | −414 |
| Profit margin | 41.21% | 34.17% | −7.04 pp |

**Profit fell by 414** because costs rose by 414 more than revenue. Margin dropped by 7.04 percentage points. The workbook has daily totals, so identifying the cause of the cost increase would require a breakdown by product or expense category.

### Check the full six weeks

These reference values were calculated directly from the sample. Use them to check the agent's output. The formulas assume the source rows are copied into a sheet named `Data` with the original column order.

| KPI | Formula on the summary sheet | Expected value |
| --- | --- | ---: |
| Orders | `=SUM(Data!B2:B43)` | 2,343 |
| Revenue | `=SUM(Data!C2:C43)` | 187,282.00 |
| Cost | `=SUM(Data!D2:D43)` | 119,426.00 |
| Profit | `=SUM(Data!C2:C43)-SUM(Data!D2:D43)` | 67,856.00 |
| Profit margin | `=1-SUM(Data!D2:D43)/SUM(Data!C2:C43)` | 36.23% |

The margin uses total profit divided by total revenue. Averaging daily percentages would give every day the same weight, even when revenue varies. Check for zero revenue before applying the margin formula to a different dataset.

## Architecture

```mermaid
flowchart TD
    U["Analyst in Hermes CLI"] --> H["Hermes Agent"]
    S["SOUL.md and three Excel skills"] --> H
    H <-->|"Local inference"| M["Ollama · Qwen3.5 9B"]
    H <-->|"Authenticated tool calls"| X["Excel MCP Server"]
    I["Input workbook · read only"] --> X
    X --> O["Output workbook · writable"]
    O --> R["Analyst reviews formulas and charts"]
```

### How the agent works

1. **Inspect the workbook.** Identify the sheets, date range and columns needed to answer the question.
2. **Check the data.** Look for duplicate dates, missing days, nonnumeric amounts and incomplete ranges.
3. **Choose a skill.** Use the KPI, dashboard or forecasting instructions to plan the Excel operations.
4. **Create the report.** Copy the required data into a new output workbook and link calculations to the copied cells.
5. **Verify the result.** Read back the values, inspect chart references and flag any formulas that require recalculation in Excel.

### Technology stack

| Component | Role |
| --- | --- |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | Coordinates the conversation, skills and tool calls |
| [Ollama](https://github.com/ollama/ollama) with `qwen3.5:9b` | Runs the model locally with a configured 65,536-token context |
| [Excel MCP Server 2.3.7](https://github.com/haris-musa/excel-mcp-server/tree/aa9c33d65d3967dd31723d165aa0526ccc952feb) | Provides workbook operations through Model Context Protocol |
| Docker Compose | Connects the three services and manages storage |
| Python | Prepares the local profile, credentials and sample workbook |

## Quick start

Use a fresh project folder with Python 3.9+ and Docker Desktop running Linux containers. The supplied configuration uses Docker Compose v2.30+ with BuildKit and requests an NVIDIA GPU. For CPU use, remove `gpus: all` from the Ollama service before setup. Allow enough memory for the model and its configured context.

### 1. Prepare the environment

Open PowerShell in the directory containing `setup_local.py`. Start Docker Desktop, then run the following command with internet access.

```powershell
python setup_local.py --download
```

The script creates a local `.env` if one is missing, copies the profile and sample, downloads the images and model, and builds Excel MCP from a pinned Git commit. The model is stored in the Docker volume `hermes-excel-analyst-models`.

### 2. Start and check the services

```powershell
docker compose up -d
docker compose ps
docker compose exec ollama ollama list
docker compose exec hermes hermes mcp test excel
```

Check that all three services are running, the model list contains `qwen3.5:9b` and the Excel MCP connection succeeds before opening a chat.

### 3. Open Hermes

```powershell
docker compose exec hermes hermes chat
```

Inside Hermes, run `/reload-skills` followed by `/skills list --enabled-only`. Look for `excel-kpi`, `excel-dashboard` and `excel-forecasting`.

For later sessions, start the services with `docker compose up -d` and open Hermes again. Stop the services with `docker compose down`.

## Prompts to try

### Investigate the change in profit

> Use excel-kpi to read the Sales sheet in /data/input/sales.xlsx. Check for missing and duplicate dates. Compare March 8–14 with March 15–21, 2026. Explain how revenue, cost and profit changed. Create /data/output/kpis.xlsx with a Data sheet and a Summary sheet containing formulas for both weeks and all six weeks. Report any formulas you cannot verify.

### Build a dashboard

> Use excel-dashboard to create /data/output/dashboard.xlsx from /data/input/sales.xlsx. Show total orders, revenue, profit and margin at the top. Add a weekly revenue versus cost chart and highlight weeks when revenue rose but profit fell. Check the chart's source range and the KPI formulas.

### Evaluate a seven-day forecast

> Use excel-forecasting on /data/input/sales.xlsx. Train on the first 35 days and reserve April 5–11 for evaluation. Compare a seven-day moving average with a linear trend. Predict the whole holdout without using any holdout actuals as inputs. Report mean absolute error for each method. Refit the better method on all 42 days and forecast April 12–18 in /data/output/forecast.xlsx. Explain the limits of a single holdout week.

### جرّبي سؤالًا بالعربي

> حلّلي ملف `/data/input/sales.xlsx` وقارني الأسبوع من 8 إلى 14 مارس بالأسبوع من 15 إلى 21 مارس. هل ارتفع الربح مع المبيعات؟ وضّحي أثر التكاليف بالأرقام، واحفظي الحسابات بصيغ Excel في ملف جديد داخل `/data/output` مع الحفاظ على الملف الأصلي.

## Project structure

| Path | Purpose |
| --- | --- |
| [setup_local.py](setup_local.py) | Prepares files and optionally downloads dependencies |
| [docker-compose.yml](docker-compose.yml) | Defines service images, network and storage |
| [profile/SOUL.md](profile/SOUL.md) | Sets the agent's role, reporting standards and review rules |
| [profile/config.yaml](profile/config.yaml) | Configures inference, Excel MCP, tool access and memory approval |
| [profile/skills/excel/](profile/skills/excel/) | Contains the three skill definitions |
| [examples/sales.xlsx](examples/sales.xlsx) | Provides the synthetic demo data |
| [.gitignore](.gitignore) | Excludes local credentials, runtime state and working files from normal Git staging |

Setup creates `runtime/hermes` for the active profile. It preserves existing files on subsequent runs. To customize an existing installation, edit the active copies and restart Hermes. Keep the repository templates free of local credentials and personal memory.

## Privacy and permissions

- **Workbook access.** Place inputs in `workspace/input`. Excel MCP sees them at `/data/input` with read-only access. Reports written to `/data/output` appear in `workspace/output`.
- **Network access.** The runtime services use an internal Docker network and publish no host ports. The download step uses internet access.
- **Credentials.** Keep `.env` private. Avoid sharing resolved Compose configuration, which can contain the token.
- **Tool access.** The Hermes profile enables terminal commands inside its container. Review requested actions and treat workbook contents as untrusted data.
- **Human review.** Open generated workbooks in Excel to check formulas, recalculated totals and chart ranges before using the results for decisions.

## Validation status

The sample calculations, configuration structure and local file preparation have been checked. The packaged configuration still needs an end-to-end Docker run to verify model responses, tool calls and generated workbooks. The figures in the demo are independently calculated benchmarks.

## Planned improvements

- Add an automated test that compares a generated KPI workbook against the sample totals.
- Publish a dashboard screenshot and a sample output workbook after verifying both in Excel.
- Evaluate forecasts across several rolling time windows and report how errors vary by week.
