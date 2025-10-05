# Employee Management System (EMS)
# --------------------------------
# A simple Python project using dictionary and functions

# Step 1 - Initial Employee Data
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Amit', 'age': 32, 'department': 'Finance', 'salary': 65000},
    103: {'name': 'Priya', 'age': 29, 'department': 'IT', 'salary': 72000},
    104: {'name': 'Rahul', 'age': 25, 'department': 'Marketing', 'salary': 48000}
}


# Step 3 - Add Employee Functionality
def add_employee():
    try:
        emp_id = int(input("Enter Employee ID: "))
        if emp_id in employees:
            print("Employee ID already exists. Please use a different ID.")
            return

        name = input("Enter Employee Name: ")
        age = int(input("Enter Employee Age: "))
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }

        print(f"✅ Employee '{name}' added successfully!\n")
    except ValueError:
        print("❌ Invalid input. Please enter valid details.\n")


# Step 4 - View All Employees
def view_employees():
    if not employees:
        print("No employees available.\n")
        return

    print("\n--- Employee Details ---")
    print("{:<10} {:<15} {:<10} {:<15} {:<10}".format("Emp ID", "Name", "Age", "Department", "Salary"))
    print("-" * 60)
    for emp_id, info in employees.items():
        print("{:<10} {:<15} {:<10} {:<15} {:<10}".format(
            emp_id, info['name'], info['age'], info['department'], info['salary']
        ))
    print()


# Step 5 - Search for Employee
def search_employee():
    try:
        emp_id = int(input("Enter Employee ID to search: "))
        if emp_id in employees:
            emp = employees[emp_id]
            print("\nEmployee Found:")
            print(f"ID: {emp_id}")
            print(f"Name: {emp['name']}")
            print(f"Age: {emp['age']}")
            print(f"Department: {emp['department']}")
            print(f"Salary: {emp['salary']}\n")
        else:
            print("Employee not found.\n")
    except ValueError:
        print("Invalid ID format. Please enter a number.\n")


# Step 2 & 6 - Menu System + Exit
def main_menu():
    while True:
        print("===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("Thank you for using the Employee Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


# Run the program
if __name__ == "__main__":
    main_menu()
