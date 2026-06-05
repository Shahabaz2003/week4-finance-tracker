import json
import os
from finance_tracker.expense import Expense

def save_to_json(expenses, filepath):
    """Saare expenses ko JSON file mein save karne ke liye"""
    data = [exp.to_dict() for exp in expenses]
    
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

def load_from_json(filepath):
    """JSON file se data load karke wapas objects banane ke liye"""
    if not os.path.exists(filepath):
        return []  
        
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
            return [Expense.from_dict(item) for item in data]
    except (json.JSONDecodeError, IOError):
        print("⚠️ Data load karne mein error aayi! Khali list se shuru kar rahe hain.")
        return []