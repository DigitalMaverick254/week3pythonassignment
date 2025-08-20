# Function to calculate the final price after applying a discount.
def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.

    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage.

    Returns:
        float: The final price after the discount, or the original price if the
               discount is less than 20%.
    """
    # Check if the discount is 20% or higher.
    if discount_percent >= 20:
        # Calculate the discount amount.
        discount_amount = price * (discount_percent / 100)
        # Calculate and return the final price.
        final_price = price - discount_amount
        return final_price
    else:
        # Return the original price if the discount is too low.
        return price


# Main part of the program to get user input and display the result.
if __name__ == "__main__":
    try:
        # Prompt the user for the original price.
        original_price = float(input("Enter the original price of the item: "))
        
        # Prompt the user for the discount percentage.
        discount_percentage = float(input("Enter the discount percentage: "))

        # Call the function to calculate the final price.
        final_price = calculate_discount(original_price, discount_percentage)

        # Print the result based on whether a discount was applied.
        if discount_percentage >= 20:
            print(f"A discount of {discount_percentage}% was applied.")
            print(f"The final price is: ${final_price:.2f}")
        else:
            print(f"No discount was applied as the percentage was less than 20%.")
            print(f"The original price is: ${original_price:.2f}")

    except ValueError:
        # Handle cases where the user enters non-numeric input.
        print("Invalid input. Please enter valid numbers for the price and discount percentage.")
    except Exception as e:
        # Handle any other unexpected errors.
        print(f"An unexpected error occurred: {e}")


