# Kakeibo Tracker User Guide

[日本語](README.md) | [English](README.en.md)

> This app was developed through AI-assisted “vibe coding.”

Kakeibo Tracker is a personal finance app for recording daily income and expenses, managing monthly budgets, and reviewing spending trends.

This illustrated guide explains how to start and use the app, protect your data, and resolve common issues.

## Table of Contents

- [Getting Started](#getting-started)
- [Starting and Stopping the App](#starting-and-stopping-the-app)
- [Page Overview](#page-overview)
- [Using Each Page](#using-each-page)
- [Recommended Routine](#recommended-routine)
- [Data Storage and Backup](#data-storage-and-backup)
- [Troubleshooting](#troubleshooting)

## Getting Started

For a smooth first-time setup, use the app in this order:

1. Double-click `start_kakeibo.bat` to start the app.
2. Add your commonly used income and expense categories on the Categories page.
3. Enter this month's budget for each expense category on the Budget page.
4. Record your daily income and expenses on the Transactions page.
5. Check your budget and actual spending on the Dashboard.

> [!TIP]
> Start with a few common categories such as Groceries, Household Supplies, and Transportation. Keeping the category list simple makes it easier to maintain the habit of recording transactions.

## Starting and Stopping the App

### Start the App

Double-click `start_kakeibo.bat` in the project folder. Your browser should open automatically after the app starts.

If the browser does not open, visit:

<http://localhost:8501>

To start the app manually, run the following commands in PowerShell:

```powershell
cd C:\claude\my-app
.venv\Scripts\python.exe -m streamlit run app.py
```

### Stop the App

Use either of the following methods:

- Double-click `stop_kakeibo.bat`.
- Press `Ctrl + C` in the terminal that opened when the app started.

> [!IMPORTANT]
> Closing the browser or terminal window may not always stop the app. Use one of the methods above to ensure that it shuts down completely.

## Page Overview

Use the menu on the left side of the screen to move between pages.

| Page | What You Can Do |
|---|---|
| 🏠 Home | Check the app and database connection |
| 🏷️ Categories | Add, rename, and delete income and expense categories |
| 💴 Transactions | Add, search, edit, and delete transactions |
| 🎯 Budget | Set a monthly budget for each expense category |
| 📊 Dashboard | Review monthly finances and compare spending with the budget |
| 📈 Trends | Review the last 12 months and spending by category |
| 💾 Backup | Find the database, export CSV files, and restore data from CSV files |

## Using Each Page

### 🏠 Home

![Home page](../images/01_home.jpg)

This page appears when the app starts. If “DB接続OK” is displayed, the app is connected to the database successfully.

### 🏷️ Categories

![Categories page](../images/02_categories.jpg)

Use the tabs at the top of the page to switch between expense and income categories.

- **Add:** Enter a name in the new-category field and select **Add**.
- **Rename:** Edit the name in the list and select **Save**.
- **Delete:** Select **Delete** for the category.

A category used by an existing transaction cannot be deleted. First change the category assigned to those transactions or delete the transactions.

### 💴 Transactions

![Transactions page](../images/03_transactions.jpg)

#### Add a Transaction

1. Select the date.
2. Select Expense or Income.
3. Select a category and enter the amount.
4. Add an optional note.
5. Select **Add**.

The available categories change when you switch between Expense and Income. The amount must be at least one yen.

#### Find Transactions

You can combine the following filters:

- Start and end dates
- One or more categories
- A keyword in the note or category name

#### Edit or Delete a Transaction

Choose a transaction in the edit/delete section below the list. Change its details and select **Update**, or select **Delete**.

### 🎯 Budget

![Budget page](../images/04_budget.jpg)

1. Select the target month using the previous- and next-month buttons.
2. Enter a budget for each expense category.
3. Select **Save**.

The total of the entered category budgets appears at the bottom of the page.

Use **Copy previous month's budget** to carry over your previous settings. Categories that already have a budget in the target month are not overwritten.

### 📊 Dashboard

![Dashboard page](../images/05_dashboard.jpg)

The Dashboard displays the following information for the selected month:

- Total income
- Total expenses
- Balance (income − expenses)
- Spending, budget, and remaining amount for each category
- Total spending compared with the combined category budget

A warning appears for any category that exceeds its budget. Use the previous- and next-month buttons to change the month.

### 📈 Trends

![Trends page](../images/06_trends.jpg)

For the 12-month period ending with the selected base month, you can review:

- Monthly income and expense trends
- Expense breakdown by category for the base month
- Spending compared with the previous month
- Spending compared with the previous three-month average

A warning appears when spending exceeds the previous month or the three-month average, helping you identify what may have caused the increase.

### 💾 Backup

![Backup page](../images/07_backup.jpg)

#### Save CSV Files

Transactions, categories, and budgets can each be downloaded as a CSV file. The files use an encoding that is easy to open in Excel.

#### Restore from CSV Files

You can restore CSV files exported from the app's Backup page.

- The categories CSV file is required.
- The transactions and budgets CSV files are optional.
- If a CSV file contains invalid data, the restore is canceled and the existing data remains unchanged.

> [!WARNING]
> Restoring replaces all current categories, transactions, and budgets with the uploaded CSV data. If you omit the transactions or budgets CSV file, that type of data will be empty after the restore. Always copy `kakeibo.db` to another location before continuing.

## Recommended Routine

| When | Action |
|---|---|
| Beginning of the month | Set this month's budget; copying the previous month can save time |
| Daily | Record income and expenses as they occur |
| About once a week | Check the remaining budget on the Dashboard |
| End of the month | Compare spending with the previous month and past average |
| Regularly | Back up the database file to another location |

## Data Storage and Backup

All categories, transactions, and budgets are stored in the following SQLite file:

```text
C:\claude\my-app\data\kakeibo.db
```

Copying this one file creates a complete backup of your data.

### Safe Backup Procedure

1. Stop the app with `stop_kakeibo.bat` or `Ctrl + C`.
2. Copy `data\kakeibo.db`.
3. Store the copy outside the project folder, such as on a USB drive or in cloud storage.

To restore the backup, stop the app and copy the backed-up `kakeibo.db` file back to the same location.

## Troubleshooting

### The Browser Does Not Open Automatically

Open <http://localhost:8501> directly in your browser.

### Changes Do Not Appear or an Error Occurs

Rerunning the page in the browser may not be enough. Stop the app, then restart it using `start_kakeibo.bat`.

### “Port 8501 is not available” Appears

The app may already be running. Open <http://localhost:8501> to check. If the page does not open, run `stop_kakeibo.bat`, then start the app again.

### A Category Cannot Be Deleted

The category is used by an existing transaction. Change the category on those transactions or delete the transactions, then try again.

### Data Is Missing or Was Deleted Accidentally

If you have a backed-up `kakeibo.db`, stop the app and restore it to:

```text
C:\claude\my-app\data\kakeibo.db
```

If you only have CSV backups, use **Restore from CSV** on the Backup page.

---

For an overview of the app, its requirements, and technology, see the project-level [README](../README.en.md).
