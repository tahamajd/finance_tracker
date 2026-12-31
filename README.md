# Personal Finance Tracker

A console-based finance tracker that helps you record
income and expenses, view summaries, filter transactions,
and generate charts.

## Features

- Add income and expense transactions
- View all transactions
- Show financial summary
- Filter by type, category, or date range
- Save a text report
- Bar chart (income vs expenses)
- Pie chart (expenses by category)
- Line chart (monthly trend)
- Store data in a CSV file

## How to Run from Python

1. Install Python.
2. Install dependencies:
   pip install -r requirements.txt
3. Run:
   python main.py

## Build Windows EXE

Install PyInstaller:

pip install pyinstaller

Build:

pyinstaller --onefile --console main.py

The executable will be available in the dist folder.

The data folder is created automatically next to the executable.
