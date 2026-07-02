# Python Programming Assignment

This repository contains three Python programs demonstrating input validation,
calculations, and conditional logic.

## Q1: ATM Withdrawal System
File: `q1_atm_withdrawal.py`

Validates a withdrawal amount against three rules:
1. Amount must be greater than 0
2. Amount must be a multiple of 500
3. Amount must not exceed the fixed balance of 5000

Run:
```
python q1_atm_withdrawal.py
```
Sample input: `2000`
Sample output:
```
Withdrawal successful. Amount: 2000
Remaining balance: 3000
```

## Q2: Restaurant Bill Calculator
File: `q2_restaurant_bill.py`

Calculates total bill from meal cost, including:
- 10% service charge
- 5% tax (on amount after service)
- 5% tip (on amount after service)

Run:
```
python q2_restaurant_bill.py
```
Sample input: `500`
Sample output:
```
Meal Cost: 500.0
Service Charge (10%): 50.0
Amount after Service: 550.0
Tax (5%): 27.5
Tip (5%): 27.5
Total Bill: 605.0
```

## Q3: Login Authentication System
File: `q3_login_authentication.py`

Validates login credentials:
1. Username must be at least 5 characters
2. Password must be at least 8 characters
3. Password must contain at least one digit

Run:
```
python q3_login_authentication.py
```
Sample input: `username: john_doe`, `password: Pass1234`
Sample output:
```
Login successful
```

## How to Run
Each file can be run independently using Python 3:
```
python <filename>.py
```
You will be prompted to enter input values in the terminal.
