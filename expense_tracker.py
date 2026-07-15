import csv
import os
import matplotlib.pyplot as plt

filename = "expenses.csv"
if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Type", "Category", "Amount"])

while True:
    print("\n===== DAILY EXPENSE TRACKER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. Show Charts")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = input("Enter Income Amount: ")

        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Income", "Salary", amount])

        print("Income Added Successfully!")

    elif choice == "2":
        category = input("Enter Expense Category: ")
        amount = input("Enter Expense Amount: ")

        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Expense", category, amount])

        print("Expense Added Successfully!")

    elif choice == "3":

        categories = {}

        with open(filename, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:

                
                if row["Type"] == "Expense":

                    category = row["Category"]

                    
                    try:
                        amount = float(row["Amount"])
                    except ValueError:
                        continue

                    if category in categories:
                        categories[category] += amount
                    else:
                        categories[category] = amount

        if len(categories) == 0:
            print("No expense data available.")
            continue

        
        plt.figure(figsize=(6,6))
        plt.pie(categories.values(),
                labels=categories.keys(),
                autopct="%1.1f%%")
        plt.title("Expense Distribution")

        
        plt.figure(figsize=(6,4))
        plt.bar(categories.keys(), categories.values())
        plt.title("Expense Bar Chart")
        plt.xlabel("Category")
        plt.ylabel("Amount")

        plt.show()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")