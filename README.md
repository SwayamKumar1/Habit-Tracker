# Habit-Tracker

## Description
Habit Tracker is a simple Python console application to help users track their daily habits. Users can add habits, view them, update their status (done/not done), delete individual habits, or clear all habits. All data is saved in a JSON file (`Habit_tracker.json`) to ensure persistence across sessions.

---

## Features
- Add new habits with name, date, and status.
- View all habits in an organized format.
- Toggle habit status between Done and Not Done.
- Delete specific habits by index.
- Clear all habits at once.
- Persistent storage using JSON.

---

## How to Use
1. Clone the repository or download the Python file.
2. Run the Python file:
   ```bash
   python habit_tracker.py
Use the menu to manage your habits interactively.

Technologies Used
Python 3.x

JSON for data storage

Sample Output
mathematica
Copy code
Habit Tracker Menu:
1. Add Habit
2. View Habits
3. Update Habit Status
4. Delete Habit
5. Clear All Habits
6. Exit
Enter your choice (1-6): 1
Enter your habit: Exercise
Enter the date (YYYY-MM-DD): 2025-09-20
Habit 'Exercise' added successfully.

Enter your choice (1-6): 2
1, Exercise - 2025-09-20 = Not done
