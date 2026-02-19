def main():
    """Main function for inventory management system."""
    print("=== Inventory Management System ===\n")
    
    # Get current inventory level with error handling
    while True:
        try:
            inventory = int(input("Enter the current inventory level: "))
            if inventory < 0:
                print("Inventory level cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
    
    # Get minimum reorder threshold with error handling
    while True:
        try:
            threshold = int(input("Enter the minimum reorder threshold: "))
            if threshold < 0:
                print("Threshold cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
    
    # Check inventory status
    print("\n=== Inventory Status ===")
    print(f"Current Inventory: {inventory} units")
    print(f"Minimum Threshold: {threshold} units")
    
    if inventory < threshold:
        print("\n⚠️  REORDER ALERT: Inventory is below minimum threshold!")
        print(f"Shortage: {threshold - inventory} units")
    else:
        print("\n✓ Inventory is above minimum threshold.")
    
    # Calculate inventory percentage relative to threshold
    try:
        percentage = (inventory / threshold) * 100
        print(f"Inventory Level: {percentage:.2f}% of threshold")
    except ZeroDivisionError:
        print("Error: Cannot calculate percentage. Threshold is zero.")


if __name__ == "__main__":
    main()
