import os
import json
from datetime import datetime


#======================================================================GLOBAL VARIABLES========================================================================
DATA_FILE = 'expenses.json'
expenses = []
income = []
CATEGORIES = ['FOOD' , 'TRANSPORT', 'SNACKS', 'UTILITIES', 'OTHER']
budgets = {
     'FOOD' : 500,
     'TRANSPORT' : 300,
     'SNACKS' : 400,
     'UTILITIES' : 100,
     'OTHER' : 200
     }

"""======================================================================MENU======================================================================"""
def menu():
    print("\n" + "="*60)
    print("💰 EXPENSE TRACKER v3.0")
    print("="*60)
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
"""======================================================================LOAD EXPENSES======================================================================"""
def load_data():
     global expenses,income,budgets

     if os.path.exists(DATA_FILE):
          try:
            with open (DATA_FILE, 'r') as file:
               data = json.load(file)
               expenses = data.get('expenses', [])
               income = data.get('income', [])
               budgets = data.get('budgets', {
                    'FOOD' : 500,
                    'TRANSPORT' : 300,
                    'SNACKS' : 400,
                    'UTILITIES' : 100,
                    'OTHER' : 200
                    })
            print(f"Loaded {len(expenses)} expenses")
          except json.JSONDecodeError:
               print("Error reading file.Starting Fresh")
               expenses = []
               income = []
               budgets = {}
     else:
          print("No existing data found.Starting Fresh")
          expenses = []
          income = []
          budgets = {}
"""======================================================================SAVE EXPENSES======================================================================"""
def save_data():
     
     data = {
          'expenses' : expenses,
          'income' : income,
          'budgets' : budgets
     }
     with open (DATA_FILE, 'w') as file:
          json.dump(data , file , indent = 2)
"""======================================================================GET ID======================================================================"""
def get_next_id():
     
     if not expenses:
          return 1
     else:
          return max(expense['id'] for expense in expenses) + 1
"""======================================================================GET INCOME ID======================================================================"""
def get_next_income_id():
     if not income:
          return 1
     return max(inc['id'] for inc in income) + 1  
"""======================================================================ADD INCOME======================================================================"""
def add_income():
     print("\n" + "="*50)
     print("ADD NEW INCOME")
     print("="*50)
#======================================================================AMOUNT======================================================================
     while True:
        try:
            amount = float(input("Enter amount: ₹"))
            if amount <= 0:
                print("Amount entered must be positive.")
                continue
            break
        except ValueError:
            print("Invalid amount ! Please enter a number.")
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
          'id' : get_next_income_id(),
          'date' : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
          'amount' : amount,
          'source' : source,
          'description' : description
     }

     income.append(inc)
     save_data()

     print(f"\n✅ Income added: ₹{amount:.2f} from {source}")
"""======================================================================VIEW ALL INCOME======================================================================"""
def view_all_income():  
     print("\n" + "="*50)
     print("ALL INCOME RECORDS")
     print("="*50)

     if not income:
          print("No income recorded yet.")
          return
     total = 0
     for inc in income:
          print(f"ID: {inc['id']} | Date: {inc['date']} | Source: {inc['source']} | Amount: ₹{inc['amount']:.2f} | Description: {inc['description']}")
          total += inc['amount']

     print("-"*50)
     print(f"Total Income: ₹{total:.2f}")
"""======================================================================SET BUDGET======================================================================"""
def set_budget():
     print("\n" + "="*50)
     print("SET MONTHLY BUDGETS")
     print("="*50)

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
                         print("  ⚠️  Budget must be positive! Keeping current.")
                    else:
                         budgets[category] = new_budget
                         print(f"  ✓ Updated {category} budget to ₹{new_budget:.2f}")
               except ValueError:
                    print("  ⚠️  Invalid input! Keeping current budget.")
"""======================================================================GET CATEGORY SPENDING======================================================================"""
def get_category_spending(category, month = None):
     if month is None:
          month = datetime.now().strftime("%Y-%m")
     total = 0
     for expense in expenses:
          if expense['date'].startswith(month) and expense['category'] == category:
               total += expense['amount']
     return total
"""======================================================================SHOW BUDGET STATUS======================================================================"""
def show_budget_status():
     print("\n" + "="*50)
     print("BUDGET STATUS - " + datetime.now().strftime("%B %Y"))
     print("="*50)

     current_month = datetime.now().strftime("%Y-%m")

     for category in CATEGORIES:
          budget = budgets.get(category, 0)
          spent = get_category_spending(category , current_month)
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
def check_budget_alert(category , amount):
     budget = budgets.get(category , 0)
     current_spent = get_category_spending(category)
     new_total = current_spent + amount
     percentage = (new_total / budget) * 100 if budget > 0 else 0

     if percentage >= 100:
          print(f"\n❌ WARNING : This expense will put you OVER your set budget!")
          print(f"   BUDGET: ₹{budget:.2f} | SPENT: ₹{current_spent:.2f} | AFTER THIS: ₹{new_total:.2f} ({percentage:.1f}%)")
          confirm = input("   Do you still want to add this expense? (y/n): ")
          return confirm.lower() == 'y'
     elif percentage >= 80:
          print(f"\n⚠️  WARNING : This expense will bring you {percentage:.1f}% close to your budget limit!")
          print(f"   BUDGET: ₹{budget:.2f} | SPENT: ₹{current_spent:.2f} | AFTER THIS: ₹{new_total:.2f} ({percentage:.1f}%)")
          return True
     
     return True
"""======================================================================ADD EXPENSE======================================================================"""
def add_expense():
     print("\n" + "="*50)
     print("ADD NEW EXPENSE")
     print("="*50)
#======================================================================AMOUNT======================================================================
     while True:
        try:
            amount = float(input("Enter amount: ₹"))
            if amount <= 0:
                print("Amount entered must be positive")
                continue
            break
        except ValueError:
            print("Invalid amount ! Please enter a number.")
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
                print("Invalid category choice!")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue
#======================================================================DESCRIPTION======================================================================
     description = input("Enter description: ")
     if not description:
          description = "No description"
#======================================================================BUDGET ALERT CHECK======================================================================
     if not check_budget_alert(category , amount):
          print("\n❌ Expense not added.\n")
          return
#======================================================================EXPENSE DICTIONARY======================================================================
     expense = {
          'id' : get_next_id(),
          'date' : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
          'amount' : amount,
          'category' : category,
          'description' : description
     }

     expenses.append(expense)
     save_data()

     print("\n✅ Expense added successfully!")
     print(f"₹{amount:.2f} | {category} | {description}")
"""======================================================================VIEW EXPENSES======================================================================"""
def view_all_expenses():
     print("\n" + "="*50)
     print("ALL EXPENSES")
     print("="*50)

     if not expenses:
          print("No expenses recorded yet.")
          return
     total = 0
     for expense in expenses:
          print(f"ID: {expense['id']} | Date: {expense['date']} | Category: {expense['category']} | Amount: ₹{expense['amount']:.2f} | Description: {expense['description']}")
          total += expense['amount']

     print("-"*50)
     print(f"Total Expenses: ₹{total:.2f}")
"""======================================================================VIEW EXPENSES BY CATEGORY======================================================================"""
def view_expenses_by_category():
     print("\n" + "="*50)
     print("VIEW EXPENSES BY CATEGORY")
     print("="*50)

     if not expenses:
          print("No expenses recorded yet.")
          return
#======================================================================GROUPING BY CATEGORY======================================================================     
     by_category = {}
     for expense in expenses:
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
def monthly_expense_summary():
     print("\n" + "="*50)
     print("MONTHLY EXPENSE SUMMARY")
     print("="*50)

     if not expenses:
          print("No expenses recorded yet.")
          return
     
     current_date = datetime.now()
     current_month = current_date.strftime("%Y-%m")
     month_name = current_date.strftime("%B %Y")
#======================================================================FILTERING EXPENSES======================================================================
     monthly_expense = [
          e for e in expenses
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
def delete_expense():
     print("\n" + "="*50)
     print("DELETE EXPENSE")
     print("="*50)

     if not expenses:
          print("No expense to delete.")
          return
     
     view_all_expenses()
    
     try:
        expense_id = int(input("\nEnter expense ID to delete (0 to cancel): "))
        
        if expense_id == 0:
            print("Cancelled.")
            return
        
        # Find and remove expense
        for i, expense in enumerate(expenses):
            if expense['id'] == expense_id:
                deleted = expenses.pop(i)
                save_data()
                print(f"\n✓ Deleted: ₹{deleted['amount']:.2f} | {deleted['category']}")
                return
        
        print(f"No expense found with ID {expense_id}")
        
     except ValueError:
        print("Invalid input!")
"""======================================================================EDIT EXPENSE======================================================================"""
def edit_expense():
    print("\n" + "="*50)
    print("✏️  EDIT EXPENSE")
    print("="*50)
    if not expenses:
          print("No expenses to edit. \n")
          return
#======================================================================SHOW ALL EXPENSES======================================================================
    view_all_expenses()
#======================================================================GET EXPENSE ID======================================================================     
    try:
            expense_id = int(input("\nEnter expense ID to edit (0 to cancel): "))

            if expense_id == 0:
               print("Cancelled.\n")
               return
#======================================================================FIND EXPENSE======================================================================
            expense = None
            for exp in expenses:
               if exp['id'] == expense_id:
                    expense = exp
                    break
            if not expense:
               print(f"❌ No expense found with ID {expense_id}\n")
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
                    print("Cancelled. \n")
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
                                    print("⚠️  Amount must be positive! Keeping current.")
                            except ValueError:
                                print("⚠️  Invalid amount! Keeping current.")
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
                                print("⚠️  Invalid category choice! Keeping current.")
                        except ValueError:
                            print("⚠️  Invalid input! Keeping current.")
#======================================================================EDIT DESCRIPTION======================================================================
                if choice in [3, 4]:
                    new_desc = input(f"New Description (current: {expense['description']}): ")
                    if new_desc.strip():
                        expense['description'] = new_desc
            except ValueError:
                print("❌ Invalid choice! No changes made.\n")
                return
#======================================================================SAVE CHANGES======================================================================
            save_data()
            print("\n✅ Expense updated successfully!")
            print("\nUpdated expense:")
            print(f"  Date:        {expense['date']}")
            print(f"  Amount:      ₹{expense['amount']:.2f}")
            print(f"  Category:    {expense['category']}")
            print(f"  Description: {expense['description']}\n")
    except ValueError:
         print("❌ Invalid input! \n")
"""======================================================================SHOW ANALYTICS======================================================================"""
def show_analytics():
    """Display comprehensive analytics"""
    print("\n" + "="*60)
    print("📊 DATA ANALYTICS")
    print("="*60 + "\n")
    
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
def show_spending_trends():
    """Show month-by-month spending trends"""
    print("\n" + "="*60)
    print("📈 SPENDING TRENDS")
    print("="*60 + "\n")
    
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
def show_financial_dashboard():
     print("\n" + "="*50)
     print("📊 FINANCIAL DASHBOARD")
     print("="*50)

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
"""======================================================================MAIN======================================================================"""
def main():
     print("\n💰 Welcome to Personal Expense Tracker!")
     load_data()

     while True:
          menu()
          try:
            choice = int(input("Select an option: "))

            if choice == 1:
                add_expense()
            elif choice == 2:
                view_all_expenses()
            elif choice == 3:
                edit_expense()
            elif choice == 4:
                delete_expense()
            elif choice == 5:
                view_expenses_by_category()
            elif choice == 6:
                monthly_expense_summary()
            elif choice == 7:
                add_income()
            elif choice == 8:
                view_all_income()
            elif choice == 9:
                show_budget_status()
            elif choice == 10:
                set_budget()
            elif choice == 11:
                show_analytics()
            elif choice == 12:
                show_spending_trends()
            elif choice == 13:
                show_financial_dashboard()
            elif choice == 0:
                print("\n👋 Thank you for using Personal Expense Tracker. Goodbye!\n")
                break
            else:
                print("\n❌ Invalid choice! Please enter number.")
          except ValueError:
            print("\n❌ Invalid input! Please enter a number.")
            continue
            
          input("\nPress Enter to continue...")

if __name__ == "__main__":
        main()