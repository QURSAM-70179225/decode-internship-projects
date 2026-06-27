# Project 1: Simple To-Do List Application

def main():
    # Initialize an empty list to store tasks
    my_tasks = []
    
    print("=== Welcome to DecodeLabs To-Do List Engine ===")
    
    while True:
        print("\nOptions:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit Application")
        
        choice = input("Select an option (1-3): ").strip()
        
        if choice == "1":
            task = input("Enter the task description: ").strip()
            if task:
                my_tasks.append(task)
                print(f"Task successfully added: '{task}'")
            else:
                print("Task cannot be empty!")
                
        elif choice == "2":
            if not my_tasks:
                print("Your to-do list is currently empty.")
            else:
                print("\n--- Your Active Tasks ---")
                # Using professional enumerate protocol to show index and value
                for index, task in enumerate(my_tasks, start=1):
                    print(f"{index}. {task}")
                    
        elif choice == "3":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()