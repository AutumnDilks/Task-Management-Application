# Task Management Application
# Built a command-line app in Python to track and manage tasks
# Implemented file-based data storage and retrieval
# Designed logic for task prioritization and status tracking

import json 
import os  

File = "tasks.json" 

# Load tasks from file 
def load_tasks():
    if os.path.exists(File):
        with open(File, 'r') as task_file:
            return json.load(task_file)
    return [] 

# Save tasks to file 
def save_tasks(tasks):
    with open(File, 'w') as task_file:
        json.dump(tasks, task_file, indent=4) 


# Add tasks 
def add_task():
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    priority = input("Enter task priority (high, medium, low): ")
    deadline = input("Enter task due date (YYYY-MM-DD): ")
    
    task = {
        'title': title,
        'description': description,
        'priority': priority,
        'deadline': deadline,
        'status': 'pending'
    }
    
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!") 




# display tasks in order priorities from(high medium low) status saying pending or completed & deadline 

def display_tasks():

    tasks = load_tasks()

    if not tasks:
        print("No tasks available.")
        return

    priority_order = {'high': 1, 'medium': 2, 'low': 3}

    tasks.sort(key=lambda x: (priority_order.get(x['priority'], 4), x['deadline']))

    RED = "\033[91m"
    YELLOW = "\033[93m"
    GREEN = "\033[92m"
    RESET = "\033[0m"

    for task in tasks:

        priority = task['priority'].strip().lower()

        if priority == 'high':
            color = RED

        elif priority == 'medium':
            color = YELLOW

        elif priority == 'low':
            color = GREEN

        else:
            color = RESET

        print(f"{color}Title: {task['title']}{RESET}")
        print(f"Description: {task['description']}")
        print(f"Priority: {task['priority']}")
        print(f"Deadline: {task['deadline']}")
        print(f"Status: {task['status']}")
        print("-" * 20) 

# complete tasks 
def complete_task():
    tasks = load_tasks()
    title = input("Enter the title of the task to mark as completed: ")
    
    for task in tasks:
        if task['title'].strip().lower() == title.strip().lower():
            task['status'] = 'completed'
            save_tasks(tasks)
            print("Task marked as completed!")
            return
    
    print("Task not found.")

# delete tasks 
def delete_task():
    tasks = load_tasks()
    title = input("Enter the title of the task to delete: ")
    
    for task in tasks:
        if task['title'].strip().lower() == title.strip().lower():
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return
    
    print("Task not found.")

# Main menu 
def main_menu():
    while True:
        print("\n Task Management Application")
        print("1. Add Task")
        print("2. Display Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit \n " )

        choice = input(" Enter your choice:  ")  
        print()

        if choice == '1':
            add_task()
        elif choice == '2':
            display_tasks()
        elif choice == '3':
            complete_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()