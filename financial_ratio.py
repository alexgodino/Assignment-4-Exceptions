def main():
    """Main function for financial ratio calculator."""
    print("=== Financial Ratio Calculator ===")
    print("Calculate the profit margin ratio (profit / revenue).\n")
    
    # Loop indefinitely until valid inputs are provided
    while True:
        try:
            # Prompt for financial data as floats
            profit = float(input("Enter profit amount: "))
            revenue = float(input("Enter revenue amount: "))
            
            # Calculate profit margin ratio
            profit_margin = (profit / revenue) * 100
        
        except ValueError:
            # Silent reprompt for invalid float inputs
            pass
        except ZeroDivisionError:
            # Silent reprompt for zero revenue
            pass
        else:
            # This block executes only if no exceptions occurred in the try block
            print("\n=== Profit Margin Analysis ===")
            print(f"Profit: ${profit:.2f}")
            print(f"Revenue: ${revenue:.2f}")
            print(f"Profit Margin Ratio: {profit_margin:.2f}%")
            
            # Check if profit margin is healthy
            if profit_margin >= 20:
                print("Status: Healthy profit margin ✓")
            elif profit_margin >= 10:
                print("Status: Acceptable profit margin")
            else:
                print("Status: Low profit margin - Review operations")
            break


if __name__ == "__main__":
    main()
