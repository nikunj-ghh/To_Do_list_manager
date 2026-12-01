
# ==========================================
# PYTHON MINI PROJECT
# TO-DO LIST MANAGER
# Presented by: Nikunj
# ==========================================

# Empty list to store tasks
tasks = []


# Function to add a new task
def add_task():
    task = input("\nEnter your task: ").strip()

    if task == "":
        print("Task cannot be empty!")
    else:
        tasks.append({"task": task, "completed": False})
        print("Task added successfully!")


# Function to view all tasks
def view_tasks():
    print("\n========== YOUR TO-DO LIST ==========")

    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        for i, task in enumerate(tasks, start=1):

            if task["completed"]:
                status = "Done"
            else:
                status = "Pending"

            print(f"{i}. {task['task']} - {status}")

    print("====================================")


# Function to complete a task
def complete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        task_number = int(input("\nEnter task number to complete: "))

        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Function to delete a task
def delete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        task_number = int(input("\nEnter task number to delete: "))

        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            print("Task deleted successfully:", removed_task["task"])
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Main function
def main():

    while True:

        print("\n========== TO-DO LIST MANAGER ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        print("========================================")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            print("\nThank you for using To-Do List Manager!")
            print("Program exited successfully.")
            break

        else:
            print("Invalid choice! Please select between 1 and 5.")


# Run the program
if __name__ == "__main__":
    main()
