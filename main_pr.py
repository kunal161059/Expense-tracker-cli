"""
step - 1 ----------Code Structure
Before coding, let's outline what you need:

Functions to add expenses
Function to view expenses
Function to show monthly summary
Function to categorize expenses
Main menu loop

"""
import csv
from datetime import datetime
import os


"""
Function 1: Add Expense
This function should:

Ask user for amount, category, and description
Get current date automatically
Save to CSV file

"""
def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Transport/Entertainment/Bills/Other): ")
    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d")
    
    # Write to CSV
    with open('expenses.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, description])
    
    print("✓ Expense added successfully!\n")


#Function 2 - view all expenses
def view_expenses():
    if not os.path.exists('expenses.csv'):
        print("No expenses recorded yet.\n")
        return
    
    with open('expenses.csv', 'r') as file:
        reader = csv.reader(file)
        print("\n--- All Expenses ---")
        print(f"{'Date':<12} {'Amount':<10} {'Category':<15} {'Description':<20}")
        print("-" * 60)
        for row in reader:
            print(f"{row[0]:<12} ${row[1]:<9} {row[2]:<15} {row[3]:<20}")
    print()


# Function 3 - Monthly summary
def monthly_summary():
    month = input("Enter month (MM): ")
    year = input("Enter year (YYYY): ")
    
    if not os.path.exists('expenses.csv'):
        print("No expenses recorded yet.\n")
        return
    
    category_totals = {}
    total = 0
    
    with open('expenses.csv', 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            expense_date = row[0]
            if expense_date.startswith(f"{year}-{month}"):
                amount = float(row[1])
                category = row[2]
                
                total += amount
                category_totals[category] = category_totals.get(category, 0) + amount
    
    print(f"\n--- Summary for {month}/{year} ---")
    print(f"{'Category':<15} {'Amount':<10}")
    print("-" * 25)
    for category, amount in category_totals.items():
        print(f"{category:<15} ${amount:<10.2f}")
    print("-" * 25)
    print(f"{'TOTAL':<15} ${total:<10.2f}\n")



# create the main menu
def main():
    print("=" * 40)
    print("  EXPENSE TRACKER")
    print("=" * 40)
    
    while True:
        print("\n1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Summary")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            monthly_summary()
        elif choice == '4':
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()


