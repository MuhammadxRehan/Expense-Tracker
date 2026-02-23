Main_File = 'expense.txt'

# Function to add expense

def add_expense():
    date = input('Enter Date (yyyy/m/d): ')
    category = input('Enter Category(Food/Travel/etc): ')
    amount = input('Enter Your amount: ')

    with open(Main_File , 'a') as file:
        file.write(f'{date},{category},{amount}\n')
        print('Amount Added successfully!')


# Function to view expense

def view_expenses():
    try:
        with open(Main_File, 'r') as file:
            expenses = file.readlines()

            if not expenses:
                print('NO Expenses Found!\n')
                return

            for expense in expenses:
                date , category , amount = expense.strip().split(',')
                print(f'Date:{date} | category:{category} | Amount: {amount}')

    except FileNotFoundError:
        print('No expense File Found..\n')


# total Calculate function 

def total_expense():
    total = 0
    try:
        with open(Main_File, 'r') as file:
            for line in file:
                date, category, amount = line.strip().split(',')
                total += float(amount)

        print(f'\nTotal Amount: {total}\n')
    
    except FileNotFoundError:
        print('NO expense File Found!')

    

# Main menu
while True:
    print("==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

    choice = input("Choose option (1-4): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Try again.\n")


