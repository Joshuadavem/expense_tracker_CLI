# Expense Tracker (CLI)

A simple command-line expense tracker built with Python. This program allows users to add expenses, view them, and calculate the total amount spent.

---

## Features

* Add new expenses
* View all saved expenses
* Calculate total spending
* Automatically saves data to a file (`expenses.txt`)

---

## How It Works

Expenses are stored in a text file in the following format:

```
food,120
transport,50
```

Each line represents a single expense with a name and amount separated by a comma. The program reads from and writes to this file using Python file handling.

---

## How to Run

1. Make sure Python is installed on your system
2. Download or clone this repository
3. Run the program:

```
python expense_tracker.py
```

4. Follow the menu prompts:

```
1. Add expense
2. View expenses
3. Show total
4. Exit
```

---

## File Structure

* `expense_tracker.py` — main program
* `expenses.txt` — stores expense data (created automatically)

---

## Skills Used

* Python fundamentals
* Loops (`while`, `for`)
* Conditionals (`if/elif`)
* File handling (`read`, `write`)
* String manipulation (`split`, `strip`)
* Error handling (`try/except`)

---

## Notes

* If no expenses exist, the program will notify the user instead of crashing
* All data is stored locally in a text file

---

## Future Improvements

* Delete or edit expenses
* Add categories (e.g., food, transport)
* Improve input validation
* Build a graphical interface

---

## Author

Created as a learning project to practice Python funda
