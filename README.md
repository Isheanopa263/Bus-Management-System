# School Bus Management System
#### Video Demo: <https://youtu.be/0jZdJ8jBuP8>
#### Description:
The **School Bus Management System** is a Python program I designed to manage and organize school bus operations efficiently. It enables a school administrator to add buses, assign routes, allocate students, and review all active buses in the system. Additionally, it allows the user to save all recorded data into a text file for easy reference and backup.

This project demonstrates the core concepts of Python programming, including **functions, loops, dictionaries, file handling, and error handling using try/except**. It also features modular design and automated testing using the `pytest` framework.

---

## Features

### Add Bus
Users can add a new bus by providing a **Bus ID**, **Driver Name**, and **Bus Capacity**.
- The system prevents duplicate Bus IDs.
- Each bus stores details such as driver name, capacity, assigned route, and allocated students.

### Assign Route
A user can assign a route to any existing bus. Routes are entered as a comma-separated list of bus stops.
- Example input: `Harare', 'Mutare`
- The system automatically formats and stores the route for that bus.

### Allocate Student
Students are assigned to buses by entering their **Student ID**, **Name**, and the **Bus ID** to which they should be allocated.
- The system checks whether the bus exists and whether it has remaining capacity.
- Each student is linked to their assigned bus in a separate `students` dictionary to avoid duplicates.

### Show All Buses
Displays all buses with their driver names, capacity (showing how many students are assigned), and routes.
- Example Output: `Bus101 | Driver: Mr. Ishe | Capacity: 35/50 | Route: ['Harare','Mutare']`


### Save Data to File
All buses and student information can be saved to a text file named `bus_data.txt`.
- The saved file includes both bus and student details in a clean, human-readable format.
- This feature ensures data persistence between sessions.

---

## File Overview

### `project.py`
This is the **main Python file** that contains all the program logic. It defines several key functions:
- `add_bus(buses)` – Adds new buses.
- `assign_route(buses)` – Assigns routes to buses.
- `allocate_student(buses, students)` – Allocates students to a specific bus.
- `show_buses(buses)` – Displays all active buses and their details.
- `save_data(buses, students)` – Saves data to `bus_data.txt`.
- `main()` – Provides a user-friendly, text-based menu to interact with the system.

The program is designed to be modular — each function performs a single task and uses dictionaries to manage in-memory data structures.

### `test_project.py`
This file contains **automated test cases** for verifying the correctness of the project functions.
It uses the `unittest.mock.patch` module to simulate user inputs for testing functions that depend on `input()` calls.
The tests ensure that buses, routes, and student allocations work as expected, and that proper validation occurs when a bus is full.

---

## Design Choices
The project uses **Python dictionaries** to simulate a small database, as they allow for fast lookups and easy nested storage of structured data (e.g., buses containing student lists). Input validation with `try/except` blocks prevents the program from crashing due to invalid input types.

Functions were designed to handle input themselves to make the `main()` loop cleaner and easier to read. This separation improves maintainability and readability. The modular approach also makes the system easier to test and expand — for instance, it could later include removing students, deleting buses, or integrating persistent storage using JSON or a database.

---

## Future Improvements
Potential enhancements include:
- Loading previously saved data from the text file on program startup.
- Converting text file saving/loading to **JSON** format for better data structure.
- Adding a graphical user interface (GUI) using Tkinter or PyQt.
- Extending the system for multiple schools or departments.

---

This project demonstrates strong understanding of Python programming fundamentals, modular design, and test-driven development. It provides a clean, functional, and educational example of managing real-world data in a structured software system.
