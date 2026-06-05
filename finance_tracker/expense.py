class Expense:
    def __init__(self, date, amount, category, description):
        self.date = date
        self.amount = float(amount)  
        self.category = category
        self.description = description

    def to_dict(self):
        """Object ko Dictionary mein badalta hai (JSON file mein save karne ke liye)"""
        return {
            "date": self.date,
            "amount": self.amount,
            "category": self.category,
            "description": self.description
        }

    @staticmethod
    def from_dict(data):
        """Dictionary se wapas Expense Object banata hai (File se data load karte waqt)"""
        return Expense(
            data['date'], 
            data['amount'], 
            data['category'], 
            data['description']
        )