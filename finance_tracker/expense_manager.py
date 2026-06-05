class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        """List mein naya expense object add karne ke liye"""
        self.expenses.append(expense)

    def get_all_expenses(self):
        """Puri expenses ki list lene ke liye"""
        return self.expenses

    def remove_expense(self, index):
        """Kisi galat entry ko delete karne ke liye"""
        try:
            self.expenses.pop(index)
            return True
        except IndexError:
            return False