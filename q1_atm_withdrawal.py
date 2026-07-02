"""
Q1: ATM Withdrawal System
Simulates an ATM withdrawal with validation checks.
"""

def atm_withdrawal(withdrawal_amount):
    current_balance = 5000  # fixed account balance

    # Validation 1: amount must be greater than 0
    if withdrawal_amount <= 0:
        print("Error: Withdrawal amount must be greater than 0")
        return False

    # Validation 2: amount must be a multiple of 500
    if withdrawal_amount % 500 != 0:
        print("Error: Withdrawal amount must be multiple of 500")
        return False

    # Validation 3: balance must be sufficient
    if withdrawal_amount > current_balance:
        print(f"Error: Insufficient balance. Available: {current_balance}")
        return False

    # All validations passed - process withdrawal
    remaining_balance = current_balance - withdrawal_amount
    print(f"Withdrawal successful. Amount: {withdrawal_amount}")
    print(f"Remaining balance: {remaining_balance}")
    return True


if __name__ == "__main__":
    amount = int(input("Enter withdrawal amount: "))
    atm_withdrawal(amount)
