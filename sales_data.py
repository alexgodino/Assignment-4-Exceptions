def get_valid_number(prompt, num_type):
    """
    Prompts the user for input and validates it's a valid number.
    
    Args:
        prompt (str): The prompt to display to the user
        num_type (type): The type to convert to (int or float)
    
    Returns:
        The validated number in the specified type
    """
    while True:
        try:
            user_input = input(prompt)
            return num_type(user_input)
        except ValueError:
            print(f"Invalid input. Please enter a valid {num_type.__name__}.")


def main():
    """Main function to handle sales data entry and revenue calculation."""
    print("=== Sales Data Entry System ===\n")
    
    # Get valid inputs using the abstracted validation function
    units_sold = get_valid_number("Enter the number of units sold: ", int)
    price_per_unit = get_valid_number("Enter the price per unit: ", float)
    
    # Calculate total revenue
    total_revenue = units_sold * price_per_unit
    
    # Display results
    print("\n=== Sales Summary ===")
    print(f"Units Sold: {units_sold}")
    print(f"Price Per Unit: ${price_per_unit:.2f}")
    print(f"Total Revenue: ${total_revenue:.2f}")


if __name__ == "__main__":
    main()
