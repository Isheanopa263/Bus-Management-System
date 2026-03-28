# Bus Management System
# This program allows a school administrator to manage school buses, assign routes, allocate students, and save data to a file.
# Function includes:
# 1. Add Bus
# 2. Assign Route
# 3. Allocate Student
# 4. Show All Buses
# 5. Save Data to File

def main():
    # Main function to run the bus management system
    buses = {}
    students = {}

    while True:
        print("\n--- School Bus Management ---")
        print("1. Add Bus")
        print("2. Assign Route")
        print("3. Allocate Student")
        print("4. Show All Buses")
        print("5. Save Data to File")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            print(add_bus(buses))
        elif choice == "2":
            print(assign_route(buses))
        elif choice == "3":
            print(allocate_student(buses, students))
        elif choice == "4":
            print("\n--- Bus Overview ---")
            print(show_buses(buses))
        elif choice == "5":
            print(save_data(buses, students))
        elif choice == "6":
            print("\nExiting...")
            break
        else:
            print("\nInvalid choice! Please enter a number between 1-6.")


def add_bus(buses):
    # Function to add a new bus
    try:
        bus_id = input("Enter Bus ID: ").strip()
        if not bus_id:
            return "Bus ID cannot be empty!\n"

        driver = input("Enter Driver Name: ").strip()
        if not driver:
            return "Driver name cannot be empty!\n"

        capacity = int(input("Enter Bus Capacity (number): ").strip())
        if capacity <= 0:
            return "Capacity must be a positive number.\n"

    except ValueError:
        return "Invalid capacity! Please enter a valid number.\n"

    if bus_id in buses:
        return f"Bus {bus_id} already exists!\n"
    buses[bus_id] = {"driver": driver, "capacity": capacity, "route": [], "students": []}
    return f"Bus {bus_id} added successfully.\n"


def assign_route(buses):
    # Function to assign a route to a bus
    bus_id = input("Enter Bus ID: ").strip()
    if bus_id not in buses:
        return "Bus not found!\n"

    stops = input("Enter stops (comma-separated): ").split(",")
    stops = [stop.strip() for stop in stops if stop.strip()]
    if not stops:
        return "Route cannot be empty!\n"

    buses[bus_id]["route"] = stops
    return f"Route assigned to {bus_id}: {stops}\n"


def allocate_student(buses, students):
    # Function to allocate a student to a bus
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        return "Student ID cannot be empty!\n"

    name = input("Enter Student Name: ").strip()
    if not name:
        return "Student name cannot be empty!\n"

    bus_id = input("Enter Bus ID to allocate: ").strip()
    if bus_id not in buses:
        return "Bus not found!\n"

    bus = buses[bus_id]
    if len(bus["students"]) >= bus["capacity"]:
        return f"Bus {bus_id} is full!\n"
    if student_id in students:
        return f"Student {student_id} already assigned to a bus!\n"

    bus["students"].append(student_id)
    students[student_id] = {"name": name, "bus_id": bus_id}
    return f"Student {name} assigned to {bus_id}.\n"


def show_buses(buses):
    # Function to display all buses and their details
    if not buses:
        return "No buses available.\n"

    output = []
    for bus_id, info in buses.items():
        output.append(
            f"{bus_id} | Driver: {info['driver']} | "
            f"Capacity: {len(info['students'])}/{info['capacity']} | "
            f"Route: {info['route']}"
        )
    return "\n".join(output) + "\n"


def save_data(buses, students):
    # Function to save bus and student data to a text file
    try:
        with open("bus_data.txt", "w") as file:
            file.write("=== SCHOOL BUS DATA ===\n\n")

            if not buses:
                file.write("No bus data available.\n\n")
            else:
                for bus_id, info in buses.items():
                    file.write(f"Bus ID: {bus_id}\n")
                    file.write(f"  Driver: {info['driver']}\n")
                    file.write(f"  Capacity: {info['capacity']}\n")
                    file.write(f"  Route: {', '.join(info['route']) if info['route'] else 'No route assigned'}\n")
                    file.write(f"  Students: {', '.join(info['students']) if info['students'] else 'None'}\n")
                    file.write("\n")

            file.write("=== STUDENT DATA ===\n\n")
            if not students:
                file.write("No student data available.\n")
            else:
                for sid, info in students.items():
                    file.write(f"Student ID: {sid} | Name: {info['name']} | Bus: {info['bus_id']}\n")

        return "Data saved successfully to 'bus_data.txt'.\n"

    except Exception as e:
        return f"Error saving data: {e}\n"


if __name__ == "__main__":
    main()
