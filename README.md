# Python Programming Assignment

This repository contains three Python programs demonstrating **input validation**, **conditional logic**, and **arithmetic calculations** using functions.

---

## Table of Contents
1. [Q1: ATM Withdrawal System](#q1-atm-withdrawal-system)
2. [Q2: Restaurant Bill Calculator](#q2-restaurant-bill-calculator)
3. [Q3: Login Authentication System](#q3-login-authentication-system)
4. [How to Run](#how-to-run)
5. [Tech Stack](#tech-stack)

---

## Q1: ATM Withdrawal System

**File:** `q1_atm_withdrawal.py`

### Problem Statement
Simulate an ATM withdrawal that validates the request before processing it, based on a fixed account balance.

### Approach / Logic
1. The account balance is fixed at **5000**.
2. The function `atm_withdrawal(withdrawal_amount)` runs three validation checks **in order**, stopping at the first one that fails:
   - **Validation 1 — Positive amount:** The withdrawal amount must be greater than 0. A withdrawal of 0 or a negative number makes no real-world sense, so it's rejected immediately.
   - **Validation 2 — Multiple of 500:** Real ATMs only dispense certain note denominations, so the amount must be exactly divisible by 500. This is checked using the modulo operator (`% 500 != 0`).
   - **Validation 3 — Sufficient balance:** The requested amount cannot exceed the current balance of 5000.
3. If all three validations pass, the function calculates the **remaining balance** (`current_balance - withdrawal_amount`), prints a success message, and returns `True`.
4. If any validation fails, it prints the specific error message for that failure and returns `False` — no further checks are performed after a failure.

### Code Walkthrough
```python
def atm_withdrawal(withdrawal_amount):
    current_balance = 5000  # fixed account balance

    if withdrawal_amount <= 0:
        print("Error: Withdrawal amount must be greater than 0")
        return False

    if withdrawal_amount % 500 != 0:
        print("Error: Withdrawal amount must be multiple of 500")
        return False

    if withdrawal_amount > current_balance:
        print(f"Error: Insufficient balance. Available: {current_balance}")
        return False

    remaining_balance = current_balance - withdrawal_amount
    print(f"Withdrawal successful. Amount: {withdrawal_amount}")
    print(f"Remaining balance: {remaining_balance}")
    return True
```

### Sample Run
**Input:** `2000`
```
Withdrawal successful. Amount: 2000
Remaining balance: 3000
```
**Return value:** `True`

### Edge Cases Considered
| Input | Reason it fails | Output |
|-------|-----------------|--------|
| `0` or `-500` | Not greater than 0 | Error: Withdrawal amount must be greater than 0 |
| `300` | Not a multiple of 500 | Error: Withdrawal amount must be multiple of 500 |
| `6000` | Exceeds balance of 5000 | Error: Insufficient balance. Available: 5000 |

---

## Q2: Restaurant Bill Calculator

**File:** `q2_restaurant_bill.py`

### Problem Statement
Calculate a restaurant's final bill, including a service charge, tax, and tip — where tax and tip are calculated **after** the service charge is added (not on the raw meal cost).

### Approach / Logic
The function `calculate_restaurant_bill(meal_cost)` performs five sequential calculations:

1. **Service Charge (10%)** — calculated directly on the meal cost:
   `service_charge = meal_cost * 0.10`
2. **Amount after Service** — the meal cost plus the service charge:
   `amount_after_service = meal_cost + service_charge`
3. **Tax (5%)** — calculated on the amount *after* service charge is added (not on the raw meal cost):
   `tax = amount_after_service * 0.05`
4. **Tip (5%)** — also calculated on the amount after service:
   `tip_amount = amount_after_service * 0.05`
5. **Total Bill** — sum of amount after service, tax, and tip:
   `total = amount_after_service + tax + tip_amount`

The order of operations matters here — tax and tip are **not** based on the original meal cost alone, but on the cost *including* the service charge. This mirrors how many restaurants actually compute bills (tax/tip applied after add-on charges).

### Code Walkthrough
```python
def calculate_restaurant_bill(meal_cost):
    service_charge = meal_cost * 0.10
    amount_after_service = meal_cost + service_charge
    tax = amount_after_service * 0.05
    tip_amount = amount_after_service * 0.05
    total = amount_after_service + tax + tip_amount

    print(f"Meal Cost: {meal_cost}")
    print(f"Service Charge (10%): {service_charge}")
    print(f"Amount after Service: {amount_after_service}")
    print(f"Tax (5%): {tax}")
    print(f"Tip (5%): {tip_amount}")
    print(f"Total Bill: {total}")

    return total
```

### Sample Run
**Input:** `500`
```
Meal Cost: 500.0
Service Charge (10%): 50.0
Amount after Service: 550.0
Tax (5%): 27.5
Tip (5%): 27.5
Total Bill: 605.0
```
**Return value:** `605.0`

### Why `float`?
The meal cost is converted using `float()` (not `int()`) because currency values often include decimals (e.g. `499.99`), and percentage calculations (10%, 5%) can produce non-whole numbers even from whole inputs.

---

## Q3: Login Authentication System

**File:** `q3_login_authentication.py`

### Problem Statement
Validate a username and password against basic security rules commonly used in real login systems.

### Approach / Logic
The function `validate_login(username, password)` checks three rules **in order**, stopping at the first failure:

1. **Validation 1 — Username length:** Must be at least 5 characters (`len(username) < 5` fails).
2. **Validation 2 — Password length:** Must be at least 8 characters (`len(password) < 8` fails).
3. **Validation 3 — Password must contain a digit:** This is checked using a `for` loop that iterates over every character in the password string, using `char.isdigit()` to test whether that character is a numeric digit (0–9). A flag variable `has_digit` starts as `False` and flips to `True` the moment a digit is found; the loop then exits early using `break` (no need to keep checking once we know there's at least one digit).

If all three checks pass, it prints `"Login successful"` and returns `True`.

### Code Walkthrough
```python
def validate_login(username, password):
    if len(username) < 5:
        print("Error: Username must be at least 5 characters")
        return False

    if len(password) < 8:
        print("Error: Password must be at least 8 characters")
        return False

    has_digit = False
    for char in password:
        if char.isdigit():
            has_digit = True
            break

    if not has_digit:
        print("Error: Password must contain at least one digit")
        return False

    print("Login successful")
    return True
```

### Sample Run
**Input:**
```
username: john_doe
password: Pass1234
```
**Output:**
```
Login successful
```
**Return value:** `True`

### Why use a loop instead of a built-in shortcut?
Python has a built-in way to check this in one line (`any(char.isdigit() for char in password)`), but the assignment specifically asked for a loop using `char.isdigit()` to make the checking logic explicit and easy to follow step-by-step — useful for understanding how validation works under the hood.

### Edge Cases Considered
| Username | Password | Reason it fails |
|----------|----------|------------------|
| `"abc"` | any | Username shorter than 5 characters |
| `"john_doe"` | `"pass12"` | Password shorter than 8 characters |
| `"john_doe"` | `"password"` | Password has no digit |

---

## How to Run

Each script is standalone and can be run with Python 3 from the terminal:

```bash
python q1_atm_withdrawal.py
python q2_restaurant_bill.py
python q3_login_authentication.py
```

You will be prompted to enter input values directly in the terminal (e.g. withdrawal amount, meal cost, or username/password).

---

## Tech Stack
- **Language:** Python 3
- **Concepts used:** Functions, conditional statements (`if`/`return`), loops (`for`), string methods (`isdigit()`), f-strings for formatted output, type casting (`int()`, `float()`)

---

## Repository Structure
```
herovired_devops-python-assignment/
├── q1_atm_withdrawal.py         # ATM withdrawal validation program
├── q2_restaurant_bill.py        # Restaurant bill calculator
├── q3_login_authentication.py   # Login credential validator
└── README.md                    # Project documentation (this file)
```
