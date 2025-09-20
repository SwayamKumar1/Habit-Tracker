import json
habits = []

def add_habit(name, date, status=False):
    habit = {
        "name": name,
        "date": date,
        "status": status
    }
    habits.append(habit)
    return f"Habit '{name}' added successfully."
def view_habits():
    if not habits:
        return "No habits to show"
    output = []
    for i, habit in enumerate(habits, start=1):
        status_text = "Done" if habit["status"] else "Not done"
        output.append(f"{i}, {habit['name']} - {habit['date']} = {status_text}")
    return "\n".join(output)

def update_habit(index):
    if 0 <= index < len(habits):
        habits[index]["status"] = not habits[index]["status"]
        return f"Habit '{habits[index]['name']}' status updated successfully."
    else:
        return "Invalid index."
def delete_habit(index):
    if 0 <= index < len(habits):
        removed = habits.pop(index)
        return f"Habit '{removed['name']}' deleted successfully."
    else:
        return "Invalid index."
def save_habits():
    global habits
    try:
        with open("Habit_tracker.json", "w") as file:
            json.dump(habits, file, indent=4)
    except FileNotFoundError:
        habits = []
def load_habits():
    global habits
    try:
        with open("Habit_tracker.json", "r") as file:
            habits = json.load(file)
    except FileNotFoundError:
        habits = []
def clear_habits():
    habits.clear()
    return " All habits cleared successfully."

def main():
    load_habits()
    while True:
        print("\nHabit Tracker Menu: ")
        print("1. Add Habit")
        print("2. View Habits")
        print("3. Update Habit Status")
        print("4. Delete Habit")
        print("5. Clear All Habits")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            name = input("Enter your habit: ").strip()
            date = input("Enter the date (YYYY-MM-DD): ").strip()
            print(add_habit(name, date))
            save_habits()

        elif choice == '2':
            print(view_habits())

        elif choice == '3':
            if habits:
                try:
                    index = int(input("Enter Habit index to toggle status: ")) - 1
                    print(update_habit(index))
                except ValueError:
                    print("Enter a valid index")
            else:
                print("No habits to update")
            save_habits()

        elif choice == '4':
            if habits:
                try:
                    index = int(input("Enter your habit index to delete: ")) 
                    print(delete_habit(index))
                except ValueError:
                    print("Enter a valid index")
            else:
                print("No habits to delete")   
            save_habits()
            
        elif choice == '5':
            print(clear_habits())
            save_habits()

        elif choice == '6':
            print("Exiting the Habit Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
