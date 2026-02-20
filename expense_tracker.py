import os
import sys
import json
import time
import hashlib
import base64
import hmac
import uuid
from datetime import datetime
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
if sys.platform == "win32":
    import msvcrt
    def secure_input(prompt=""):
        """Read password input without echoing (Windows)"""
        if prompt:
            print(prompt, end="", flush=True)
        password = ""
        while True:
            char = msvcrt.getch()
            if char == b'\r' or char == b'\n':  # Enter key
                print()  # New line after input
                break
            elif char == b'\x08':  # Backspace
                if password:
                    password = password[:-1]
                    print('\b \b', end="", flush=True)
            else:
                password += char.decode('utf-8')
                print('*', end="", flush=True)
        return password
else:
    from getpass import getpass
    def secure_input(prompt=""):
        """Fall back to getpass on non-Windows systems"""
        return getpass(prompt)
#======================================================================GLOBAL VARIABLES========================================================================
DATA_FILE = "expenses.json"
MASTER_FILE = "master.key"
SALT_SIZE = 32
fernet = None
expenses = []
income = []
budgets = {}
CATEGORIES = ['FOOD' , 'TRANSPORT', 'SNACKS', 'UTILITIES', 'OTHER']
"""======================================================================HELPING FUNCTIONS======================================================================"""
def clear_screen():
    os.system('cls' if sys.platform == "win32" else 'clear')

def print_slow(text , delay = 0.02):
    for char in text:
        print(char , end = "" , flush = True)
        time.sleep(delay)
    print()

def print_banner():
    clear_screen()
    banner = """
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║                   FINANCIAL TRACKER                      ║
║                        v3.0                              ║
║                                                          ║
║            SECURE FFINANCIAL TRACKER CLI APP             ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
"""
    print(banner)
    
def print_separator():
    print("-"*60)

def press_enter():
     input("\nPress Enter to continue...")
"""======================================================================MENU======================================================================"""
def menu():
    print("\n📊 EXPENSES")
    print("  1. Add Expense")
    print("  2. View All Expenses")
    print("  3. Edit Expense")
    print("  4. Delete Expense")
    print("  5. View by Category")
    print("  6. Monthly Summary")
    print("\n💵 INCOME")
    print("  7. Add Income")
    print("  8. View All Income")
    print("\n📈 ANALYTICS & BUDGETS")
    print("  9. Budget Status")
    print(" 10. Set Budgets")
    print(" 11. Data Analytics")
    print(" 12. Spending Trends")
    print(" 13. Financial Dashboard")
    print("\n 0. Exit")
    print("="*60)
"""======================================================================GET ID======================================================================"""
def get_next_id():
     
     if not expenses:
          return 1
     else:
          return max(expense['id'] for expense in expenses) + 1
"""======================================================================INCOME CLASS======================================================================"""
class Income:
     def __init__(self , income = None):
          self.income = income if income is not None else []   
     """======================================================================GET INCOME ID======================================================================"""
     def get_next_income_id(self):
          if not self.income:
               return 1
          return max(inc['id'] for inc in self.income) + 1  
     """======================================================================ADD INCOME======================================================================"""
     def add_income(self):
          clear_screen()
          print_banner()
          print("  ➕  ADD NEW INCOME")
          print_separator()
          print()
     #======================================================================AMOUNT======================================================================
          while True:
               try:
                    amount = float(input("Enter amount: ₹"))
                    if amount <= 0:
                         print_slow("Amount entered must be positive.")
                         press_enter()
                         continue
                    break
               except ValueError:
                    print_slow("Invalid amount ! Please enter a number.")
                    press_enter()
                    continue
     #======================================================================SOURCE======================================================================
          print("\n Common Sources:")
          sources = ['Salary' , 'Freelance' , 'Investments' , 'Pocket Money' , 'Other']
          for i ,source in enumerate (sources , 1):
               print(f"{i}. {source}")
          
          source_input = input("Enter Source (or number):").strip()
          
          try:
               choice = int(source_input)
               if 1 <= choice <= len(sources):
                    source = sources[choice - 1]
               else:
                    source = source_input
          except ValueError:
               source = source_input if source_input else "Other"
     #======================================================================DESCRIPTION=================================================================
          description = input('Enter Description (optional): ').strip()
          if not description:
               description = f"{source} Income"
     #======================================================================INCOME DICTIONARY======================================================================
          inc = {
               'id' : self.get_next_income_id(),
               'date' : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
               'amount' : amount,
               'source' : source,
               'description' : description
          }

          self.income.append(inc)
          data_obj = Data(fernet)
          data_obj.save_data()

          print_slow(f"\n✅ Income added: ₹{amount:.2f} from {source}")
     """======================================================================VIEW ALL INCOME======================================================================"""
     def view_all_income(self):  
          clear_screen()
          print_banner()
          print("  ➕  VIEW ALL INCOME")
          print_separator()
          print()

          if not self.income:
               print_slow("No income recorded yet.")
               press_enter()
               return
          total = 0
          for inc in self.income:
               print(f"ID: {inc['id']} | Date: {inc['date']} | Source: {inc['source']} | Amount: ₹{inc['amount']:.2f} | Description: {inc['description']}")
               total += inc['amount']

          print("-"*50)
          print(f"Total Income: ₹{total:.2f}")
"""======================================================================EXPENSE CLASS======================================================================"""
class Expense:
     def __init__(self , expenses = None):
          self.expenses = expenses if expenses is not None else []
     """======================================================================ADD EXPENSE======================================================================"""
     def add_expense(self):
          clear_screen()
          print_banner()
          print("  ➕  ADD NEW EXPENSE")
          print_separator()
          print()
     #======================================================================AMOUNT======================================================================
          while True:
               try:
                    amount = float(input("Enter amount: ₹"))
                    if amount <= 0:
                         print_slow("Amount entered must be positive")
                         press_enter()
                         continue
                    break
               except ValueError:
                    print_slow("Invalid amount ! Please enter a number.")
                    press_enter()
                    continue
     #======================================================================CATEGORY======================================================================     
          print("\n Select Category:")
          for i , category in enumerate(CATEGORIES , 1):
               print(f"{i}.{category}")

          while True:
               try:
                    choice = int(input("Enter choice (1-5): "))
                    if 1 <= choice <= len(CATEGORIES):
                         category = CATEGORIES[choice - 1]
                    else:
                         print_slow("Invalid category choice!")
                         press_enter()
                         continue
                    break
               except ValueError:
                    print_slow("Invalid input! Please enter a number.")
                    press_enter()
                    continue
     #======================================================================DESCRIPTION======================================================================
          description = input("Enter description: ")
          if not description:
               description = "No description"
     #======================================================================BUDGET ALERT CHECK======================================================================
          bud = Budget(fernet)
          if not bud.check_budget_alert(category , amount):
               print_slow("\n❌ Expense not added.\n")
               press_enter()
               return
     #======================================================================EXPENSE DICTIONARY======================================================================
          self.expense = {
               'id' : get_next_id(),
               'date' : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
               'amount' : amount,
               'category' : category,
               'description' : description
          }

          self.expenses.append(self.expense)
          data_obj = Data()
          data_obj.save_data()

          print("\n✅ Expense added successfully!")
          print(f"₹{amount:.2f} | {category} | {description}")
     """======================================================================VIEW EXPENSES======================================================================"""
     def view_all_expenses(self):
          clear_screen()
          print_banner()
          print("VIEW ALL EXPENSES")
          print_separator()
          print()

          if not self.expenses:
               print_slow("No expenses recorded yet.")
               press_enter()
               return
          total = 0
          for expense in expenses:
               print(f"ID: {expense['id']} | Date: {expense['date']} | Category: {expense['category']} | Amount: ₹{expense['amount']:.2f} | Description: {expense['description']}")
               total += expense['amount']

          print("-"*50)
          print(f"Total Expenses: ₹{total:.2f}")
     """======================================================================VIEW EXPENSES BY CATEGORY======================================================================"""
     def view_expenses_by_category(self):
          clear_screen()
          print_banner()
          print("VIEW EXPENSES BY CATEGORY")
          print_separator()
          print()

          if not self.expenses:
               print_slow("No expenses recorded yet.")
               press_enter()
               return
     #======================================================================GROUPING BY CATEGORY======================================================================     
          by_category = {}
          for expense in self.expenses:
               category = expense['category']
               if category not in by_category:
                    by_category[category] = []
               by_category[category].append(expense)
     #======================================================================DISPLAY CATEGORY======================================================================
          grand_total = 0
          for category in sorted(by_category.keys()):
               category_expenses = by_category[category]
               category_total = sum(exp['amount'] for exp in category_expenses)

               print(f"\n{category.upper()}")
               print("-"*50)

               for expense in category_expenses:
                    print(f"{expense['date']} | ₹{expense['amount']:.2f} | {expense['description']}")
               
               print(f"  {'Subtotal:':<20} ₹{category_total:>8.2f}")
               grand_total += category_total
          
          print("\n" + "="*50)
          print(f"GRAND TOTAL: ₹{grand_total:.2f}")   
     """======================================================================MONTHLY SUMMARY======================================================================"""
     def monthly_expense_summary(self):
          clear_screen()
          print_banner()
          print("VIEW MONTHLY EXPENSE SUMMARY")
          print_separator()
          print()

          if not self.expenses:
               print_slow("No expenses recorded yet.")
               press_enter()
               return
          
          current_date = datetime.now()
          current_month = current_date.strftime("%Y-%m")
          month_name = current_date.strftime("%B %Y")
     #======================================================================FILTERING EXPENSES======================================================================
          monthly_expense = [
               e for e in self.expenses
               if e['date'].startswith(current_month)
          ]
          
          if not monthly_expense:
               print(f"No expenses recorded for {month_name}.")
               return
     #======================================================================DISPLAY MONTHLY EXPENSES======================================================================
          print(f"\nExpenses for {month_name}:")
          print("-"*50)

          total = 0
          for expense in monthly_expense:
               print(f"{expense['date']} , ₹{expense['amount']:.2f} , {expense['category']} , {expense['description']}")
               total += expense['amount']
          
          print("-"*50)
          print(f"Total Expenses for {month_name}: ₹{total:.2f}")
     """======================================================================DELETE EXPENSE======================================================================"""
     def delete_expense(self):
          clear_screen()
          print_banner()
          print("DELETE AN EXPENSE")
          print_separator()
          print()

          if not self.expenses:
               print_slow("No expense to delete.")
               press_enter()
               return
          
          self.view_all_expenses()
     
          try:
               expense_id = int(input("\nEnter expense ID to delete (0 to cancel): "))
               
               if expense_id == 0:
                    print("Cancelled.")
                    return
               
               # Find and remove expense
               for i, expense in enumerate(self.expenses):
                    if expense['id'] == expense_id:
                         deleted = self.expenses.pop(i)
                         data_obj = Data()
                         data_obj.save_data()
                         print(f"\n✓ Deleted: ₹{deleted['amount']:.2f} | {deleted['category']}")
                         return
               
               print_slow(f"No expense found with ID {expense_id}")
          
          except ValueError:
               print_slow("Invalid input!")
     """======================================================================EDIT EXPENSE======================================================================"""
     def edit_expense(self):
          clear_screen()
          print_banner()
          print("EDIT AN EXPENSE")
          print_separator()
          print()
          if not self.expenses:
                    print_slow("No expenses to edit. \n")
                    press_enter()
                    return
     #======================================================================SHOW ALL EXPENSES======================================================================
          self.view_all_expenses()
     #======================================================================GET EXPENSE ID======================================================================     
          try:
               expense_id = int(input("\nEnter expense ID to edit (0 to cancel): "))

               if expense_id == 0:
                    print_slow("Cancelled.\n")
                    press_enter()
                    return
     #======================================================================FIND EXPENSE======================================================================
               expense = None
               for exp in self.expenses:
                    if exp['id'] == expense_id:
                         expense = exp
                         break
               if not expense:
                    print_slow(f"❌ No expense found with ID {expense_id}\n")
                    press_enter()
                    return
     #======================================================================SHOW CURRENT EXPENSE======================================================================
               print("\n Current Expense: ")
               print(f"  Date:        {expense['date']}")
               print(f"  Amount:      ₹{expense['amount']:.2f}")
               print(f"  Category:     {expense['category']}")
               print(f"  Description:        {expense['description']}")
     #======================================================================WHATS TO EDIT======================================================================
               print("\n What would you like to edit?")
               print("1. Amount")
               print("2. Category")
               print("3. Description")
               print("4. All of the above")
               print("0. Cancel")

               choice = int(input("\n Choose option: "))
               try:
                    if choice == 0:
                         print_slow("Cancelled. \n")
                         press_enter()
                         return
     #======================================================================EDIT AMOUNT======================================================================
                    if choice in [1, 4]:
                         new_amount = input(f"New Amount (current: ₹{expense['amount']:.2f}): ₹")
                         if new_amount.strip():
                              try:
                                   amount = float(new_amount)
                                   if amount > 0:
                                        expense['amount'] = amount
                                   else:
                                        print_slow("⚠️  Amount must be positive! Keeping current.")
                              except ValueError:
                                   print_slow("⚠️  Invalid amount! Keeping current.")
     #======================================================================EDIT CATEGORY======================================================================                           
                    if choice in [2, 4]:
                         print("\nCategories:")
                         for i, cat in enumerate(CATEGORIES, 1):
                              print(f"{i}. {cat}")
                         
                         cat_choice = input(f"New Category (current: {expense['category']}): ")
                         if cat_choice.strip():
                              try:
                                   cat_idx = int(cat_choice) - 1
                                   if 0 <= cat_idx < len(CATEGORIES):
                                        expense['category'] = CATEGORIES[cat_idx]
                                   else:
                                        print_slow("⚠️  Invalid category choice! Keeping current.")
                              except ValueError:
                                   print_slow("⚠️  Invalid input! Keeping current.")
     #======================================================================EDIT DESCRIPTION======================================================================
                    if choice in [3, 4]:
                         new_desc = input(f"New Description (current: {expense['description']}): ")
                         if new_desc.strip():
                              expense['description'] = new_desc
               except ValueError:
                    print_slow("❌ Invalid choice! No changes made.\n")
                    return
     #======================================================================SAVE CHANGES======================================================================
               data_obj = Data()
               data_obj.save_data()
               print("\n✅ Expense updated successfully!")
               print("\nUpdated expense:")
               print(f"  Date:        {expense['date']}")
               print(f"  Amount:      ₹{expense['amount']:.2f}")
               print(f"  Category:    {expense['category']}")
               print(f"  Description: {expense['description']}\n")
          except ValueError:
               print_slow("❌ Invalid input! \n")
"""======================================================================BUDGET CLASS======================================================================"""
class Budget:
     def __init__(self):
          pass
     """======================================================================SET BUDGET======================================================================"""
     def set_budget(self):
          clear_screen()
          print_banner()
          print("SET BUDGETS FOR CATEGORIES")
          print_separator()
          print()

          print("Current Budgets:")
          for category in CATEGORIES:
               current = budgets.get(category, 0)
               print(f"{category}: ₹{current:.2f}")
          print("-"*50)

          for category in CATEGORIES:
               current = budgets.get(category, 0)
               user_input = input(f"{category} (current: ₹{current:.2f}) - Enter new budget or press Enter to keep current: ")
               if user_input.strip():
                    try:
                         new_budget = float(user_input)
                         if  new_budget < 0:
                              print_slow("  ⚠️  Budget must be positive! Keeping current.")
                         else:
                              budgets[category] = new_budget
                              print_slow(f"  ✓ Updated {category} budget to ₹{new_budget:.2f}")
                    except ValueError:
                         print_slow("  ⚠️  Invalid input! Keeping current budget.")
     """======================================================================GET CATEGORY SPENDING======================================================================"""
     def get_category_spending(self, category , month = None):
          if month is None:
               month = datetime.now().strftime("%Y-%m")
          total = 0
          for expense in expenses:
               if expense['date'].startswith(month) and expense['category'] == category:
                    total += expense['amount']
          return total
     """======================================================================SHOW BUDGET STATUS======================================================================"""
     def show_budget_status(self):
          clear_screen()
          print_banner()
          print("BUDGET STATUS")
          print_separator()
          print()
          current_month = datetime.now().strftime("%Y-%m")

          for category in CATEGORIES:
               budget = budgets.get(category, 0)
               spent = self.get_category_spending(category , current_month)
               remaining = budget - spent
               percentage = ((spent / budget) * 100) if budget > 0 else 0
     #======================================================================VISUAL BUDGET BAR======================================================================
               bar_width = 30
               filled = int(bar_width * min(spent / budget , 1.0)) if budget > 0 else 0
               bar = "█" * filled + "░" * (bar_width - filled)
     #======================================================================COLOR CODING======================================================================
               if percentage >= 100:
                    status = "🔴 OVER BUDGET!"
                    color = "\033[91m"
               elif percentage >= 80:
                    status = "⚠️  Warning"
                    color = "\033[93m"
               elif percentage >= 60:
                    status = "⚡ Good"
                    color = "\033[93m"
               else:
                    status = "✅ Excellent"
                    color = "\033[92m"
               
               print(f"{category}")
               print(f"  Budget:    ₹{budget:,.2f}")
               print(f"  Spent:     ₹{spent:,.2f}")
               print(f"  Remaining: {color}₹{remaining:,.2f}\033[0m")
               print(f"  [{bar}] {percentage:.1f}% - {status}")
               print()
     """======================================================================CHECK BUDGET ALERT======================================================================"""
     def check_budget_alert(self , category , amount):
          budget = budgets.get(category , 0)
          current_spent = self.get_category_spending(category)
          new_total = current_spent + amount
          percentage = (new_total / budget) * 100 if budget > 0 else 0

          if percentage >= 100:
               print_slow(f"\n❌ WARNING : This expense will put you OVER your set budget!")
               print(f"   BUDGET: ₹{budget:.2f} | SPENT: ₹{current_spent:.2f} | AFTER THIS: ₹{new_total:.2f} ({percentage:.1f}%)")
               confirm = input("   Do you still want to add this expense? (y/n): ")
               return confirm.lower() == 'y'
          elif percentage >= 80:
               print_slow(f"\n⚠️  WARNING : This expense will bring you {percentage:.1f}% close to your budget limit!")
               print(f"   BUDGET: ₹{budget:.2f} | SPENT: ₹{current_spent:.2f} | AFTER THIS: ₹{new_total:.2f} ({percentage:.1f}%)")
               return True
          
          return True
"""======================================================================ANALYTICS CLASS======================================================================"""
class Analytics:
     def __init__(self):
          pass
     """======================================================================SHOW ANALYTICS======================================================================"""
     def show_analytics(self):
          clear_screen()
          print_banner()
          print("EXPENSE ANALYTICS")
          print_separator()
          print()
          
          if not expenses:
               print("No expenses to analyze.\n")
               return
          #======================================================================CALCULATE STATS======================================================================
          total_expenses = sum(exp['amount'] for exp in expenses)
          avg_expense = total_expenses / len(expenses)
          
          amounts = [exp['amount'] for exp in expenses]
          highest_expense = max(expenses, key=lambda x: x['amount'])
          lowest_expense = min(expenses, key=lambda x: x['amount'])
          #======================================================================CATEGORY BREAKDOWN======================================================================
          category_totals = {}
          for exp in expenses:
               cat = exp['category']
               category_totals[cat] = category_totals.get(cat, 0) + exp['amount']
          #======================================================================TIME-BASED ANALYTICS======================================================================
          current_month = datetime.now().strftime("%Y-%m")
          this_month_expenses = [e for e in expenses if e['date'].startswith(current_month)]
          this_month_total = sum(e['amount'] for e in this_month_expenses)
          #======================================================================CALCULATE DAILY AVERAGE======================================================================
          if this_month_expenses:
               days_in_month = datetime.now().day
               daily_avg = this_month_total / days_in_month
          else:
               daily_avg = 0
          #======================================================================DISPLAY ANALYTICS======================================================================
          print("📈 OVERALL STATISTICS")
          print("-" * 60)
          print(f"Total Expenses:        ₹{total_expenses:,.2f}")
          print(f"Number of Transactions: {len(expenses)}")
          print(f"Average per Transaction: ₹{avg_expense:,.2f}")
          print()
          
          print(f"Highest Expense:       ₹{highest_expense['amount']:,.2f}")
          print(f"  └─ {highest_expense['category']} - {highest_expense['description']}")
          print(f"     on {highest_expense['date'][:10]}")
          print()
          
          print(f"Lowest Expense:        ₹{lowest_expense['amount']:,.2f}")
          print(f"  └─ {lowest_expense['category']} - {lowest_expense['description']}")
          print(f"     on {lowest_expense['date'][:10]}")
          print()
          
          print("📊 CATEGORY BREAKDOWN")
          print("-" * 60)
          #======================================================================SORT CATEGORIES BY AMOUNT SPENT======================================================================
          sorted_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
          
          for category, total in sorted_categories:
               percentage = (total / total_expenses * 100) if total_expenses > 0 else 0
          #======================================================================CREATE VISUAL BAR====================================================================================
               bar_width = 30
               filled = int(bar_width * percentage / 100)
               bar = "█" * filled + "░" * (bar_width - filled)
               
               print(f"{category:<12} ₹{total:>10,.2f} [{bar}] {percentage:.1f}%")
          
          print()
          print("📅 CURRENT MONTH (" + datetime.now().strftime("%B %Y") + ")")
          print("-" * 60)
          print(f"Total Spent:           ₹{this_month_total:,.2f}")
          print(f"Number of Transactions: {len(this_month_expenses)}")
          print(f"Daily Average:         ₹{daily_avg:,.2f}")
          print(f"Days in Month:         {datetime.now().day}")
          print()
     """======================================================================SPENDING TRENDS======================================================================"""
     def show_spending_trends(self):
          clear_screen()
          print_banner()
          print("SPENDING TRENDS")
          print_separator()
          print()
          if not expenses:
               print("No data to analyze.\n")
               return
          #======================================================================GROUP BY MONTH======================================================================
          monthly_spending = {}
          for exp in expenses:
               month = exp['date'][:7]  # YYYY-MM
               monthly_spending[month] = monthly_spending.get(month, 0) + exp['amount']  
          #======================================================================DISPLAY TRENDS======================================================================
          sorted_months = sorted(monthly_spending.keys())
          
          print("Month-by-Month Spending:\n")
          
          max_spending = max(monthly_spending.values())
          
          for month in sorted_months:
               total = monthly_spending[month]        
          #======================================================================CREATE VISUAL BAR======================================================================
               bar_width = 40
               filled = int(bar_width * total / max_spending)
               bar = "█" * filled
               
               month_name = datetime.strptime(month, "%Y-%m").strftime("%B %Y")
               print(f"{month_name:<15} ₹{total:>10,.2f} {bar}")  
          #======================================================================CALCULATE TRENDS======================================================================
          if len(sorted_months) >= 2:
               prev_month = monthly_spending[sorted_months[-2]]
               curr_month = monthly_spending[sorted_months[-1]]
               change = curr_month - prev_month
               change_pct = (change / prev_month * 100) if prev_month > 0 else 0
               
               print()
               if change > 0:
                    print(f"📈 Spending INCREASED by ₹{change:,.2f} ({change_pct:+.1f}%) from last month")
               elif change < 0:
                    print(f"📉 Spending DECREASED by ₹{abs(change):,.2f} ({change_pct:+.1f}%) from last month")
               else:
                    print(f"➡️  Spending UNCHANGED from last month")
          
          print()
     """======================================================================FINANCIAL DASHBOARD======================================================================"""
     def show_financial_dashboard(self):
          clear_screen()
          print_banner()
          print("FINANCIAL DASHBOARD")
          print_separator()
          print()
          current_month = datetime.now().strftime("%Y-%m")
     #======================================================================CALCULATE INCOME======================================================================
          monthly_income = sum(inc['amount'] for inc in income if inc['date'].startswith(current_month))
          total_income = sum(inc['amount'] for inc in income)
     #======================================================================CALCULATE EXPENSES======================================================================
          monthly_expenses = sum(exp['amount'] for exp in expenses if exp['date'].startswith(current_month))
          total_expenses = sum(exp['amount'] for exp in expenses)
     #======================================================================CALCULATE SAVINGS======================================================================
          monthly_savings = monthly_income - monthly_expenses
          total_savings = total_income - total_expenses
          savings_rate = ((total_savings / total_income) * 100) if total_income > 0 else 0
     #======================================================================DISPLAY DASHBOARD======================================================================
          month_name = datetime.now().strftime("%B %Y")

          print(f"📅 {month_name}")
          print("=" * 60)
          print()
     
          print("💰 INCOME")
          print(f"  This Month:  ₹{monthly_income:>12,.2f}")
          print()
     
          print("💸 EXPENSES")
          print(f"  This Month:  ₹{monthly_expenses:>12,.2f}")
          print()
     
          print("💎 SAVINGS")
          print(f"  This Month:  ₹{monthly_savings:>12,.2f}")
          print(f"  All Time:    ₹{total_savings:>12,.2f}")
          print(f"  Savings Rate: {savings_rate:>11.1f}%")
          print()
          print("=" * 60)
     #======================================================================VISUALIZATION======================================================================
          if monthly_income > 0:
               expense_pct = (monthly_expenses / monthly_income) * 100
               savings_pct = (monthly_savings / monthly_income) * 100

               bar_width = 40
               expense_bar = int(bar_width * (expense_pct / 100))
               saving_bar = int(bar_width * (savings_pct / 100))

               print("📊 Income Distribution: ")
               print(f"  [{'█' * expense_bar}{'░' * (saving_bar)}]")
               print(f"  Expenses: {expense_pct:.1f}% | Savings: {savings_pct:.1f}%")
               print()
               print("=" * 60)
     #======================================================================HEALTH INDICATORS======================================================================
          if savings_rate >= 30:
               health = "🔵 Outstanding! You're a savings pro."
          elif savings_rate >= 20:
               health = "🟢 Excellent! You're saving well."
          elif savings_rate >= 10:
               health = "🟡 Good, Try to save more."
          elif savings_rate >= 0:
               health = "🟠 Caution! Consider reducing expenses."
          else:
               health = "🔴 Alert! You're spending more than you earn."
          
          print(f"💡 Financial Health: {health}\n")
"""======================================================================DATA CLASS======================================================================"""
class Data:
     def __init__(self , fernet):
          self.fernet = fernet
     """======================================================================LOAD EXPENSES======================================================================"""
     def load_data(self):
          global expenses, income, budgets
          if os.path.exists(DATA_FILE):
               try:
                    with open (DATA_FILE, 'rb') as f:
                         encrypted_data = f.read()
                         decrypted_data = self.fernet.decrypt(encrypted_data)
                         data = json.loads(decrypted_data.decode('utf-8'))
                         expenses = data.get('expenses', [])
                         income = data.get('income', [])
                         budgets = data.get('budgets', {})
                    print(f"Loaded {len(expenses)} expenses")
               except json.JSONDecodeError:
                    print("Error reading file.Starting Fresh")
                    expenses = []
                    income = []
                    budgets = {}
               except InvalidToken:
                    print("Error: Unable to decrypt expenses — wrong master password or corrupted file.")
                    expenses = []
                    income = []
                    budgets = {}
               except Exception as e:
                    print(f"Error loading expenses: {e}")
                    return None
          else:
               print("No existing data found.Starting Fresh")
               expenses = []
               income = []
               budgets = {}
     """======================================================================SAVE EXPENSES======================================================================"""
     def save_data(self):
          data = {
               'expenses' : expenses,
               'income' : income,
               'budgets' : budgets
          }
          try:
               json_data = json.dumps(data , indent = 2)
               encrypted_data = self.fernet.encrypt(json_data.encode('utf-8'))
               with open (DATA_FILE, 'wb') as f:
                    f.write(encrypted_data)
               print("✅ Data saved successfully.")
          except Exception as e:
               print(f"❌ Error saving data: {e}")
"""======================================================================MASTER PASSWORD CLASS======================================================================"""
class MasterPassword:
    def __init__(self, password, salt):

        self.password = password
        self.salt = salt
#=================================================================Hash Password=================================================================
    def hash_password(self, password=None, salt=None):
        pwd = password if password is not None else self.password
        slt = salt if salt is not None else self.salt
        return hashlib.pbkdf2_hmac('sha256' , pwd.encode('utf-8') , slt , 100000)
#=================================================================Verify Password=================================================================
    def verify_master_password(self, password):
        if not os.path.exists(MASTER_FILE):
            return False
        try:
            with open(MASTER_FILE , "r") as f:
                data = json.load(f)
            salt = bytes.fromhex(data['salt'])
            stored_hash = bytes.fromhex(data['hash'])
            temp_mp = MasterPassword(password, salt)
            password_hash = temp_mp.hash_password()

            return hmac.compare_digest(password_hash, stored_hash)
        
        except Exception as e:
            print(f"❌ Error verifying password: {e}")
            return False
#=================================================================Create Master Password=================================================================    
    def create_master_password(self):
        clear_screen()
        print_banner()
        print("  🔐  FIRST TIME SETUP")
        print_separator()
        print("""
            Welcome to Secure Password Manager!

            You need to create a MASTER PASSWORD.
            This is the ONE password that protects all your others.

            ⚠️  WARNING: If you forget this password,
                your data CANNOT be recovered!

            Requirements:
                • At least 8 characters
                • One uppercase letter  (A-Z)
                • One lowercase letter  (a-z)
                • One number            (0-9)
                • One special character (!@#$...)
            """)
        print_separator()

        while True:
            password = secure_input("Enter master password: ")
            check = all([len(password) >= 8,
                         any(c.islower() for c in password),
                         any(c.isupper() for c in password),
                         any(c.isdigit() for c in password), 
                         any(not c.isalnum() for c in password)]) 
            
            if not check: 
                print("❌ Password does not meet requirements. Try again.")
                continue
            confirm = secure_input("Confirm master password: ")
            if password != confirm:
                print("❌ Passwords don't match!")
                continue

            salt = os.urandom(SALT_SIZE)
            password_hash = self.hash_password(password , salt)
            data = {
                'salt': salt.hex(),
                'hash': password_hash.hex()
            }
            with open(MASTER_FILE , "w") as f:
                json.dump(data , f)
            print("✅ Master password created successfully!")
            return password
#=================================================================Login=================================================================
    def login(self):
        clear_screen()
        print_banner()
        print("  🔑  LOGIN")
        print_separator()
        print("\nEnter your master password to unlock your vault.\n")

        attempts = 3
        while attempts > 0:
            password = secure_input("Enter master password: ")               
            if self.verify_master_password(password):
                print("✅ Login successful!")
                return password
            else:
                attempts -= 1
                if attempts > 0:
                    print(f"❌ Incorrect password! {attempts} attempt(s) remaining.")
                else:
                    print("❌ Too many failed attempts. Exiting for security.")
                    return None
        return None
"""======================================================================ENCRYPTION CLASS======================================================================"""
class Encryption:   
    def __init__(self, password, salt):

        self.password = password
        self.salt = salt
#=================================================================Derive Key=================================================================
    def derive_key(self):

        kdf = PBKDF2HMAC(algorithm = hashes.SHA256(), length = 32, salt = self.salt, iterations = 100000)
        key = base64.urlsafe_b64encode(kdf.derive(self.password.encode()))
        
        return key
#=================================================================Get Encryption Key=================================================================    
    def get_encryption_key(self):

        with open(MASTER_FILE, 'r') as f:
            data = json.load(f)
    
        self.salt = bytes.fromhex(data['salt'])
        key = self.derive_key()
        
        return Fernet(key)
"""======================================================================MAIN MENU======================================================================"""
def main_menu():
     inc = Income(income)
     exp = Expense(expenses)
     bud = Budget()
     ana = Analytics()
     while True:
          clear_screen()
          print_banner()
          print_separator()
          menu()
          print_separator()
          try:
            choice = int(input("Select an option: "))

            if choice == 1:
               exp.add_expense()
            elif choice == 2:
               exp.view_all_expenses()
            elif choice == 3:
               exp.edit_expense()
            elif choice == 4:
               exp.delete_expense()
            elif choice == 5:
               exp.view_expenses_by_category()
            elif choice == 6:
               exp.monthly_expense_summary()
            elif choice == 7:
               inc.add_income()
            elif choice == 8:
               inc.view_all_income()
            elif choice == 9:
               bud.show_budget_status()
            elif choice == 10:
               bud.set_budget()
            elif choice == 11:
               ana.show_analytics()
            elif choice == 12:
               ana.show_spending_trends()
            elif choice == 13:
               ana.show_financial_dashboard()
            elif choice == 0:
               clear_screen() 
               print_banner()
               print_slow("\n👋 Thank you for using Personal Expense Tracker. Goodbye!\n" , delay = 0.05)
               time.sleep(1.5)
               clear_screen()
               break
            else:
                print_slow("\n❌ Invalid choice! Please enter number." , delay = 0.06)
                time.sleep(1.5)
          except ValueError:
            print_slow("\n❌ Invalid input! Please enter a number." , delay = 0.06)
            continue          
"""======================================================================MAIN======================================================================"""
def main():
     print_slow("\n" + "-"*60 , delay = 0.02)
     print_slow("💰 Welcome to Personal Expense Tracker!")
     print_slow("-"*60 , delay = 0.02)

     if not os.path.exists(MASTER_FILE):
        mp = MasterPassword("", b"")
        master_password = mp.create_master_password()
        if not master_password:
            return
     else:
        mp = MasterPassword("", b"")
        master_password = mp.login()
        if not master_password:
            return
     enc = Encryption(master_password , b"")
     global fernet
     fernet = enc.get_encryption_key()
     data_obj = Data(fernet)
     data = data_obj.load_data()
     if data is not None:
          print_slow("\n❌ Failed to load data. Exiting." , delay = 0.05)
          time.sleep(1.5)
          return
     main_menu()

if __name__ == "__main__":
        main()