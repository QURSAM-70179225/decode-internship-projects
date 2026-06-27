# Project 2: Simple Expense Tracker Application

def main():
    # Initialize the accumulator state variable outside the execution loop
    total_spent = 0.0
    
    print("=== Welcome to DecodeLabs Expense Tracker Engine ===")
    print("Enter your expenses one by one. Type 'quit' at any time to finish.")
    print("-" * 50)
    
    while True:
        user_input = input("Enter expense amount or 'quit': ").strip().lower()
        
        # Kill Switch / Sentinel verification
        if user_input == 'quit':
            print("\nExecution halted via sentinel value.")
            break
            
        # Poka-Yoke / Type-Safety error-handling barrier
        try:
            expense = float(user_input)
            if expense < 0:
                print("Expense cannot be negative! Please enter a valid amount.")
                continue
            
            # State mutation phase
            total_spent += expense
            print(f"Added ${expense:.2f}. Running Total: ${total_spent:.2f}")
            
        except ValueError:
            print("Invalid Data! Please enter a valid number or type 'quit'.")

    # Output Presentation Layer
    print("-" * 50)
    print(f"FINAL TOTAL SPENT: ${total_spent:.2f}")
    print("==================================================")

if __name__ == "__main__":
    main()