from datetime import date
#data ကျန်အောင် json save & load
import json
from pathlib import Path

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

    #inside expenses // json data save & load
    def to_dict(self):
        return  {
            "amount": self.amount,
            "category":self.category,
            "note": self.note,
            "date":self.date
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            amount=data["amount"],
            category=data["category"],
            note=data.get("note", ""),
            spent_date=data.get("date"),
        )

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
    #delete expenses
    def delete_expenses(self,index):
        if not isinstance(index, int) or isinstance(index,bool):
            return None   
        if 0 <= index < len(self.expenses):
            return self.expenses.pop(index)
        return None


    #json data save & load / exit လိုက်လည်း old data ကျန်မယ်
    def save_to_file(self,filepath="expenses.json"):
        data = [exp.to_dict() for exp in self.expenses]
        Path(filepath).write_text(json.dumps(data, indent=2), encoding = "utf-8")

    def load_from_file(self, filepath="expenses.json"):
        path = Path(filepath)
        if not path.exists():
            return 0
        raw = json.loads(path.read_text(encoding="utf-8"))
        self.expenses = [Expense.from_dict(item) for item in raw]
        return len(self.expenses)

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

#safe input helper // crash မဖြစ်အောင် 
def read_amount(prompt = "Amount (MMK) is: "):
    while True:
        raw = input(prompt).strip().replace(",","")
        try:
            amount = int(raw)
            if amount <= 0: #user input amount limit
                print("! Amount must be greater than zero MMK.")
            elif amount > 300000: 
                print("! Reached your limit amount")
                continue
            return amount
        except ValueError:
            print(" ! Number only | example : 3500.")

def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(" ! Cannot be empty.")

def print_expenses(expenses):
    if not expenses:
        print(" No expenses found.")
        return
    for i , exp in enumerate(expenses,start=1): #deleteပြီး id number ပျောက်သောက်မဖြစ်အောင် enumerate
        print(f"{i} {exp.format_row()}")

def run_cli(filepath="expenses.json"): #json data save & load
    tracker = BudgetTracker()
    loaded = tracker.load_from_file(filepath) #json old data backup
    if loaded:
        print(f"loaded {loaded} expenses form {filepath}")

    while True:
        print("\n1. ADD | 2. View | 3. Filter | 4. Summary | 5. Delete | 6. Exit ")
        choice = input("Choose (1-6) :").strip()

        if choice == "1":
            amt = read_amount()
            if tracker.total_spent() + amt > 300000: #expenses limit ထား
                print("Over Limit amount!!")
                continue
            cata = read_non_empty("Category: ")
            note = input("Note (optional) :").strip()
            exp = tracker.add_expense(amt,cata,note)
            tracker.save_to_file(filepath) #data ထည့်ပြီးရင် သိမ်းထားရန် json data save & load
            print(f" + saved : {exp.format_row()}")

        elif choice == "2":
            print_expenses(tracker.list_expenses())

        elif choice == "3":
            cata = read_non_empty("Filter category: ")
            print_expenses(tracker.filter_by_category(cata))

        elif choice == "4":
            summary = tracker.category_summary()
            if not summary:
                print("No Expenses recorded Yet")
            else:
                print("---Category Summary---")
                for cata, total in summary.items():
                    if total > 300000:
                         print("Over Limit Amount!!!")
                    print(f"{cata:<10}\t : {total:>9,} MMK")
                print(f"Total\t\t :{tracker.total_spent():>9,} MMK")

        elif choice == "5":
                    expenses = tracker.list_expenses()
                    if not expenses :
                        print("No expenses to Delete") 
                        continue
                    print_expenses(expenses)
                    del_exp = read_amount("\nEnter you want to delete expenses number \t:") -1
                    removed = tracker.delete_expenses(del_exp)
                    if removed is None:
                        print("Invalid expenses number!")
                    else:
                        tracker.save_to_file(filepath)
                        print(f"Delete Successfully")

        elif choice == "6":
            tracker.save_to_file(filepath) # exit လိုက်လည်း old data သိမ်းရန် json data save & load
            break
        else:
            print(" ! Invalid choice . Please entry Number 1 to 6")

run_cli()






    











        