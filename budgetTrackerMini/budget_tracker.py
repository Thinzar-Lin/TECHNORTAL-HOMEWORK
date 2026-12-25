from datetime import date

class Expense:
    def __init__(self,amount,category,note="",spent_date=None):
        if isinstance(amount,bool) or not isinstance(amount,int) or amount<=0:
            raise ValueError("Amount must be a positive integer(MMK).")

        clean_category = str(category).strip().title()
        if not clean_category:
            raise ValueError("Category cannot be empty") #raise => errorတက်ရင် ပြဖို့ ကိုယ်တိုင်ဖန်တီးထားတာ

        self.amount = amount
        self.category = clean_category
        self.note = str(note).strip() or "-"
        self.date = spent_date or date.today().isoformat() # user input date သို့မဟုတ် user input မထည့်ရင် လက်ရှိdate

    def format_row(self):
        return f"[{self.date}] {self.category:<10} | {self.amount:>9,} MMK | {self.note}"

# if __name__ == "__main__":
#     dayone_expense = Expense(3500,"  Food  ","Ice Coffee")
#     print(dayone_expense.format_row())

#     daytwo_expense = Expense(5000,"Stationary","")
#     print(daytwo_expense.format_row())

#     # daythree_expense = Expense(-500,"Gym Fees","Bad")
#     # print(daythree_expense.format_row())

#     dayfour_expense = Expense(0," ","Empty Category")
#     print(dayfour_expense.format_row())
    
#     try:
#         Expense(-800,"Snack","Candy")
#     except ValueError as err:
#         print("Caught:",err)

class BudgetTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self,amount,category,note="",spent_date=None):
        expense = Expense(amount,category,note,spent_date)
        self.expenses.append(expense)
        return expense

    def list_expenses(self):
        return list(self.expenses)

    def total_spent(self):
        return sum(exp.amount for exp in self.expenses)

    def filter_by_category(self,category):
        target = str(category).strip().lower()
        return [exp for exp in self.expenses if exp.category.lower() == target]

    def category_summary(self):
        summary = {}
        for exp in self.expenses:
            summary[exp.category] = summary.get(exp.category, 0 ) + exp.amount
        return summary

tracker = BudgetTracker()
assert tracker.total_spent() == 0

tracker.add_expense(3500,"food","Coffee")
tracker.add_expense(5000,"Transport","Grab")
tracker.add_expense(7500,"Food","Cake")

assert tracker.total_spent() == 16000
assert len(tracker.filter_by_category("food")) == 2
assert tracker.filter_by_category("Travel") == []
assert tracker.category_summary() == {
    "Food" : 11000,
    "Transport" : 5000,
}
print("Slide 2 All Tests Passed")








        