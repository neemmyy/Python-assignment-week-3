# Assignment 3: Discount Calculator

# Step 1: Define the function
def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    Only applies the discount if it is 20% or higher.
    """
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price  # Discount too low, return original price

# Step 2: Ask the user for input
original_price = float(input("Enter the original price of the item: "))
discount = float(input("Enter the discount percentage: "))

# Step 3: Use the function to calculate final price
final_price = calculate_discount(original_price, discount)

# Step 4: Print the result
if final_price == original_price:
    print("No discount applied. The price remains:", original_price)
else:
    print("Discount applied! The final price is:", final_price)
