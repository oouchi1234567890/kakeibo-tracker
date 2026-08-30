# Kakeibo Tracker

[日本語](README.md) | [English](README.en.md)

A personal finance tracker designed to visualize your monthly finances and help you understand whether you are staying within budget and avoiding unnecessary spending.

The app makes it easy to record daily income and expenses and compare your budget with actual spending.

## Illustrated User Guide

See the illustrated user guide for first-time setup, instructions for each page, backup procedures, and troubleshooting.

[日本語の操作ガイドを開く](docs/README.md) | **[Open the English user guide](docs/README.en.md)**

## Table of Contents

- [Overview](#overview)
- [Illustrated User Guide](#illustrated-user-guide)
- [Key Features](#key-features)
- [Technology](#technology)
- [Requirements and Setup](#requirements-and-setup)
- [Running the App](#running-the-app)
- [Basic Workflow](#basic-workflow)
- [Pages](#pages)
- [Data Storage and Backup](#data-storage-and-backup)
- [Troubleshooting](#troubleshooting)
- [Related Documentation](#related-documentation)
- [Licenses](#licenses)

## Overview

- Monthly budget management
- Income and expense recording and history
- Budget-versus-actual comparisons
- Financial trend analysis and comparison charts
- Local data storage with SQLite
- CSV export and restore

The app helps make spending visible so that you can quickly see whether you are staying within your monthly budget. As your records accumulate, they also make it easier to review unnecessary spending at the end of each month.

## Key Features

- Add, edit, and delete income and expense records
- Manage income and expense categories
- Set monthly budgets by category
- View a summary of the current month's finances on the dashboard
- Review past spending trends in charts
- Back up and restore data using the SQLite database or CSV files

## Technology

- Python + Streamlit
- SQLite for local file storage
- pandas + plotly for aggregation and charts

## Requirements and Setup

| Item | Details |
|---|---|
| Python | 3.13.14 |
| Streamlit | 1.61.1 |
| pandas | 3.0.5 |
| plotly | 6.9.0 |
| Database | SQLite through Python's standard `sqlite3` module |
| Environment | Local web app for Windows, used in a browser without authentication |

Dependencies are listed in [requirements.txt](requirements.txt). A virtual environment is already available in `.venv`. If necessary, install the dependencies with:

```powershell
cd C:\claude\my-app
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Running the App

### Quick Start

Double-click `start_kakeibo.bat`.

### Start Manually

```powershell
cd C:\claude\my-app
.venv\Scripts\python.exe -m streamlit run app.py
```

The browser should open automatically. If it does not, open `http://localhost:8501` directly in your browser.

### Stop the App

- Press `Ctrl + C` in the terminal running the app
- Or run `stop_kakeibo.bat`

## Basic Workflow

1. At the beginning of the month, set your monthly budget on the Budget page.
2. Record income and expenses as they occur on the Transactions page.
3. Check your budget usage on the Dashboard.
4. At the end of the month, review trends and compare them with previous periods.
5. Back up your data regularly.

## Pages

| Page | Description |
|---|---|
| 🏠 Home | Check the database connection |
| 🏷️ Categories | Add, edit, and delete income and expense categories |
| 💴 Transactions | Add, list, filter, edit, and delete transactions |
| 🎯 Budget | Set a monthly budget for each expense category |
| 📊 Dashboard | View the monthly financial summary and budget performance |
| 📈 Trends | Review monthly spending trends and historical comparisons |
| 💾 Backup | Back up data, export CSV files, and restore data from CSV files |

## Data Storage and Backup

Data is stored at:

`C:\claude\my-app\data\kakeibo.db`

You can back up the complete SQLite database file or export and restore individual datasets as CSV files.

### Restoring from CSV

- The categories CSV file is required.
- The transactions and budgets CSV files are optional.
- Always back up the existing SQLite database before restoring.
- If invalid data is detected, the restore is canceled and the existing data remains unchanged.

## Troubleshooting

### The page does not update or an error appears

Using **Rerun** in the browser may not be enough. Press `Ctrl + C` in the terminal to stop the app completely, then start it again.

### "Port 8501 is not available" appears at startup

The app may already be running in another terminal. Instead of starting another instance, check the existing browser window or open `http://localhost:8501`.

### Data is missing

Restore a backed-up `kakeibo.db` file to `C:\claude\my-app\data\kakeibo.db`. If you only have CSV backups, restore them from the Backup page.

## Related Documentation

- [Illustrated user guide](docs/README.en.md) — Detailed instructions for each page
- [docs/manual.md](docs/manual.md) — User instructions in Japanese
- [docs/roadmap.md](docs/roadmap.md) — Feature list and implementation history in Japanese
- [docs/tech-decision.md](docs/tech-decision.md) — Technical decision background in Japanese

## Licenses

The project mainly uses permissive libraries that allow personal use.

| Component | License | Personal Use |
|---|---|---|
| Python | PSF License Version 2 | Allowed |
| Streamlit | Apache License 2.0 | Allowed |
| pandas | BSD 3-Clause License | Allowed |
| plotly | MIT License | Allowed |
| SQLite | Public domain | Allowed |

For private personal use, these components may be used under their standard license terms. Refer to each library's official license documentation for details.
