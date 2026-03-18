## Expense Tracker

import os

base_dir = os.path.dirname(__file__)
file_path = os.path.join(base_dir, "expenses.txt")          # Finds the folder to put the txt file in




while True: 
    print('1. Add expense')
    print('2. View expenses')
    print('3. Show total')                  ## Shows the menu
    print('4. Exit')

    choice = input("Choose: ")

    if choice == '1':
        expense_name = input('What is your new expense name?: ')
        amount = input('What is the amount of the expense?: ')
        with open(file_path, 'a') as file:                                          ## Adds the expense
            file.write(f'{expense_name},{amount}\n')
            print(f'Your new added expense: {expense_name},{amount}')
    elif choice == '2':
        try:
            with open(file_path, 'r') as file:
                lines = file.readlines()
                for i, line in enumerate(lines, start=1):           ## Views your expenses
                    line = line.strip()
                    name, amount = line.split(",")

                    print('Your expenses: ')
                    print(f'{i}. {name} - ${amount}')
        except FileNotFoundError:
            print('No expenses yet!')
    elif choice == '3':
        try: 
            with open(file_path, 'r') as file:
                lines = file.readlines()
                total = 0
                for line in lines:
                                                                            ## Shows you the total of your expenses
                    line = line.strip()
                    name, amount = line.split(",")
                    
                    amount = float(amount)
                    total += amount
            print(f'Total: ${total}')
        except FileNotFoundError:
            print('No expenses yet!')
    elif choice == '4':
        print('Goodbye!')                               ## Quits the program
        break         


