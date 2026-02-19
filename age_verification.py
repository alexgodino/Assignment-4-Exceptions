def get_customer_age():
    """
    Prompts the user for their age and validates it's a positive integer.
    Loops until a valid positive integer is provided.
    
    Returns:
        int: A valid positive integer representing the customer's age
    """
    while True:
        try:
            age = int(input("Enter your age: "))
            if age <= 0:
                print("Age must be a positive number. Please try again.")
                continue
            return age
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def main():
    """Main function for age verification system."""
    print("=== Marketing Campaign Age Verification ===\n")
    
    # Get customer age using the validation function
    customer_age = get_customer_age()
    
    # Demonstrate NameError handling with commented-out variable
    # promotion_name = "18+ Adult Promotion"  # Intentionally commented out
    
    try:
        print(f"\nCustomer Age: {customer_age} years old")
        # This will raise NameError since promotion_name is commented out above
        print(f"Default Promotion: {promotion_name}")
    except NameError as e:
        print(f"Note: Variable access error caught. {e}")
        print("Setting default promotion name...")
        promotion_name = "General Marketing Promotion"
    
    # Check eligibility for age-restricted promotions
    print("\n=== Promotion Eligibility Check ===")
    if customer_age >= 18:
        print(f"✓ Customer is ELIGIBLE for age-restricted promotions (18+)")
        print(f"Promotion: {promotion_name}")
        print("\nAvailable age-restricted promotions:")
        print("  - Premium Member Discount (18+)")
        print("  - Exclusive Adult Product Line")
        print("  - Early Access to New Adult Products")
    else:
        print(f"✗ Customer is NOT eligible for age-restricted promotions")
        print(f"Customer must be 18 years old to qualify.")
        print(f"Current age: {customer_age} years old")
        print(f"Recommended promotion: {promotion_name}")
        print("  - Youth-Friendly Offers")
        print("  - Family Bundle Discounts")


if __name__ == "__main__":
    main()
