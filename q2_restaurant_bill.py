"""
Q2: Restaurant Bill Calculator
Calculates total bill including service charge, tax, and tip.
"""

def calculate_restaurant_bill(meal_cost):
    # Step 1: Service charge (10% of meal cost)
    service_charge = meal_cost * 0.10

    # Step 2: Amount after service
    amount_after_service = meal_cost + service_charge

    # Step 3: Tax (5% of amount after service)
    tax = amount_after_service * 0.05

    # Step 4: Tip (5% of amount after service)
    tip_amount = amount_after_service * 0.05

    # Step 5: Total bill
    total = amount_after_service + tax + tip_amount

    print(f"Meal Cost: {meal_cost}")
    print(f"Service Charge (10%): {service_charge}")
    print(f"Amount after Service: {amount_after_service}")
    print(f"Tax (5%): {tax}")
    print(f"Tip (5%): {tip_amount}")
    print(f"Total Bill: {total}")

    return total


if __name__ == "__main__":
    cost = float(input("Enter meal cost: "))
    calculate_restaurant_bill(cost)
