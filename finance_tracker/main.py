import os
from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.file_handler import save_to_json, load_from_json
from finance_tracker import reports
from finance_tracker.utils import validate_date, validate_amount

DATA_FILE = os.path.join("data", "expenses.json")

def main():
    manager = ExpenseManager()
    
    saved_expenses = load_from_json(DATA_FILE)
    manager.expenses = saved_expenses

    while True:
        print("\n" + "=" * 40)
        print("          PERSONAL FINANCE TRACKER")
        print("=" * 40)
        print("1. Naya Kharcha Add Karein (Add Expense)")
        print("2. Saare Kharche Dekhein (View Expenses)")
        print("3. Kul Kharcha Dekhein (Total Spending)")
        print("4. Category ke Hisaab se Report Dekhein")
        print("0. Exit (Save aur Bahar Niklein)")
        print("=" * 40)
        
        choice = input("\nApna option chunein (0-4): ").strip()
        
        if choice == '1':
            print("\n--- NAYA KHARCHA ADD KAREIN ---")
            
            # Date input aur validation
            while True:
                date = input("Date daalein (YYYY-MM-DD) ya aaj ke liye 'today' likhein: ").strip()
                if date.lower() == 'today':
                    from datetime import date as dt
                    date = str(dt.today())
                    break
                if validate_date(date):
                    break
            
            while True:
                amount = input("Amount (₹) daalein: ").strip()
                if validate_amount(amount):
                    break
            
            category = input("Category daalein (e.g., Food, Transport, Bills): ").strip().capitalize()
            description = input("Choti si tafseel (Description) daalein: ").strip()
            
            # Naya expense object banakar manager mein add karna
            new_expense = Expense(date, amount, category, description)
            manager.add_expense(new_expense)
            # Saath hi saath file mein save bhi kar dete hain
            save_to_json(manager.get_all_expenses(), DATA_FILE)
            print("✅ Kharcha kamyabi se save ho gaya!")

        elif choice == '2':
            print("\n--- SAARE KHARCHE ---")
            expenses = manager.get_all_expenses()
            if not expenses:
                print("Abhi tak koi kharcha nahi likha gaya hai.")
            else:
                for i, exp in enumerate(expenses, 1):
                    print(f"{i}. [{exp.date}] {exp.category}: ₹{exp.amount} - {exp.description}")

        elif choice == '3':
            print("\n--- KUL KHARCHA (TOTAL SPENDING) ---")
            total = reports.get_total_spending(manager.get_all_expenses())
            print(f"💰 Aapne ab tak kul ₹{total} kharch kiye hain.")

        elif choice == '4':
            print("\n--- CATEGORY BREAKDOWN ---")
            breakdown = reports.get_category_breakdown(manager.get_all_expenses())
            if not breakdown:
                print("Koi data nahi hai.")
            else:
                for cat, amt in breakdown.items():
                    print(f"📁 {cat}: ₹{amt}")

        elif choice == '0':
            # Bahar nikalte waqt final save
            save_to_json(manager.get_all_expenses(), DATA_FILE)
            print("\nData save kar diya gaya hai. App use karne ke liye Shukriya! 🙏")
            break
        else:
            print("❌ Galat option! Kripya 0 se 4 ke beech hi chunein.")

if __name__ == "__main__":
    main()