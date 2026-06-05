from datetime import datetime

def validate_date(date_text):
    """Check karta hai ki date YYYY-MM-DD format mein hai ya nahi"""
    try:
        datetime.strptime(date_text, '%Y-%m-%d')
        return True
    except ValueError:
        print("❌ Galat format! Kripya date YYYY-MM-DD format mein hi likhein (e.g., 2026-06-05).")
        return False

def validate_amount(amount_text):
    """Check karta hai ki amount ek sahi positive number hai ya nahi"""
    try:
        amount = float(amount_text)
        if amount <= 0:
            print("❌ Amount hamesha 0 se bada hona chahiye!")
            return False
        return True
    except ValueError:
        print("❌ Galat input! Amount mein sirf numbers likhein.")
        return False