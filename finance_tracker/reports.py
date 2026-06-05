def get_total_spending(expenses):
    """Saare kharchon ka kul jod (Total) nikalne ke liye"""
    return sum(exp.amount for exp in expenses)

def get_category_breakdown(expenses):
    """Kis category mein kitna kharcha hua, uska breakdown"""
    breakdown = {}
    for exp in expenses:
        if exp.category in breakdown:
            breakdown[exp.category] += exp.amount
        else:
            breakdown[exp.category] = exp.amount
    return breakdown