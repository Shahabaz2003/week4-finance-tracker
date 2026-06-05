# Personal Finance Tracker

A comprehensive personal finance tracking application built in Python that helps users manage their expenses, categorize spending, and generate insightful reports.

## 🚀 Features
- Add new expenses with complete input validation (Date & Amount).
- View all recorded expenses in a clean list.
- Calculate total spending automatically.
- Generate category-wise expense breakdown reports.
- Data persistence using JSON format (auto-saves on exit).

## 📂 Project Structure
- `run.py`: Entry point to start the application.
- `finance_tracker/main.py`: Handles the user menu and UI flow.
- `finance_tracker/expense.py`: Blueprint/Class for a single expense.
- `finance_tracker/expense_manager.py`: Manages the list of expenses.
- `finance_tracker/file_handler.py`: Handles JSON saving and loading.
- `finance_tracker/utils.py`: Validates dates and amounts.
- `finance_tracker/reports.py`: Calculates statistics and breakdown.
- `data/expenses.json`: Storage file where data is saved.

## 💻 How to Run
1. Open your terminal in the project root folder.
2. Run the following command:
   ```bash
   python run.py