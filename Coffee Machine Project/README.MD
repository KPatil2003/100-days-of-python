# ☕ Coffee Machine

A Python-based Coffee Machine simulator built as part of the **100 Days of Code – Python Bootcamp**. This project simulates the working of a real coffee vending machine by managing resources, processing coin payments, and preparing coffee based on the user's choice.

---

## 📌 Features

* Choose from three drinks:

  * Espresso
  * Latte
  * Cappuccino
* Displays the current machine resources.
* Checks whether enough ingredients are available.
* Accepts coin input from the user.
* Calculates the total amount inserted.
* Verifies whether the payment is sufficient.
* Returns change when extra money is inserted.
* Deducts ingredients after a successful purchase.
* Tracks the total money earned by the machine.
* Allows the machine to be turned off using a secret command.

---

## 🛠️ Technologies Used

* Python 3
* Dictionaries
* Functions
* Loops
* Conditional Statements
* User Input
* Variables

---

## 📂 Project Structure

```text
CoffeeMachine/
│── main.py
└── README.md
```

---

## 🚀 How to Run

1. Install Python 3 on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code or any Python IDE.
4. Run the program:

```bash
python main.py
```

---

## ☕ Available Drinks

| Drink      | Water (ml) | Milk (ml) | Coffee (g) | Cost ($) |
| ---------- | ---------: | --------: | ---------: | -------: |
| Espresso   |         50 |         0 |         18 |     1.50 |
| Latte      |        200 |       150 |         24 |     2.50 |
| Cappuccino |        250 |       100 |         24 |     3.00 |

---

## 💡 Available Commands

| Command      | Description                                  |
| ------------ | -------------------------------------------- |
| `espresso`   | Order an Espresso                            |
| `latte`      | Order a Latte                                |
| `cappuccino` | Order a Cappuccino                           |
| `report`     | Display available resources and total profit |
| `off`        | Turn off the coffee machine                  |

---

## 🔄 Project Workflow

1. Ask the user to choose a drink.
2. Check whether the selected drink is available.
3. Verify that sufficient resources exist.
4. Request coin input from the user.
5. Calculate the total amount inserted.
6. Validate the transaction.
7. Return change if necessary.
8. Deduct the required ingredients.
9. Serve the selected coffee.
10. Repeat until the user enters `off`.

---

## 📸 Sample Output

```text
What would you like? (espresso/latte/cappuccino): latte

Please insert coins.
How many quarters? 10
How many dimes? 0
How many nickles? 0
How many pennies? 0

Here is $0.00 in change.
Here is your latte ☕. Enjoy!
```

---

## 📚 Concepts Practiced

* Dictionaries
* Nested Dictionaries
* Functions
* Function Parameters
* Return Values
* While Loops
* If-Else Statements
* User Input
* Resource Management
* Basic Program Design
* Problem Solving

---

## 🎯 Learning Outcome

This project demonstrates how to break a real-world problem into smaller functions and combine Python fundamentals to build a complete command-line application.

---

## 👨‍💻 Author

**Khanderaya Mali Patil**

Built as part of the **100 Days of Code – Python Bootcamp** to strengthen Python programming and problem-solving skills.
