def get_valid_float(prompt):
    """
    Helper function to validate float input.
    Loops until a valid float is provided.
    
    Args:
        prompt (str): The prompt to display to the user
    
    Returns:
        float: A valid float value
    """
    while True:
        try:
            user_input = input(prompt)
            value = float(user_input)
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def validate_adjustment_percentage(percentage):
    """
    Validates that the adjustment percentage is within acceptable range (0-100).
    Checks for negative percentages using if-else.
    
    Args:
        percentage (float): The adjustment percentage to validate
    
    Returns:
        bool: True if percentage is valid, False otherwise
    """
    if percentage < 0:
        print("Error: Adjustment percentage cannot be negative.")
        return False
    elif percentage > 100:
        print("Error: Adjustment percentage cannot exceed 100%.")
        return False
    else:
        return True


def main():
    """Main function for salary adjustment simulator."""
    print("=== Employee Salary Adjustment Simulator ===\n")
    
    # Get current salary using helper function with input validation
    current_salary = get_valid_float("Enter employee's current salary: $")
    
    # Get and validate adjustment percentage
    while True:
        adjustment_percent = get_valid_float("Enter adjustment percentage (0-100): ")
        
        # Check if percentage is within valid range
        if validate_adjustment_percentage(adjustment_percent):
            break
    
    # Calculate new salary
    adjustment_amount = (current_salary * adjustment_percent) / 100
    new_salary = current_salary + adjustment_amount
    
    # Display results
    print("\n=== Salary Adjustment Results ===")
    print(f"Current Salary: ${current_salary:,.2f}")
    print(f"Adjustment Percentage: {adjustment_percent}%")
    print(f"Adjustment Amount: ${adjustment_amount:,.2f}")
    print(f"New Salary: ${new_salary:,.2f}")
    
    # Show comparison
    print("\n=== Salary Comparison ===")
    print(f"Increase: ${adjustment_amount:,.2f}")
    if adjustment_percent > 0:
        print("Status: Salary increased ✓")
    elif adjustment_percent == 0:
        print("Status: No change")
    else:
        print("Status: Salary decreased")


if __name__ == "__main__":
    main()
