from unittest.mock import patch
from project import add_bus, assign_route, allocate_student, show_buses


def test_add_bus():
    buses = {}
    with patch("builtins.input", side_effect=["Bus101", "Mr. Sharma", "50"]):
        result = add_bus(buses)
    assert "added successfully" in result
    assert "Bus101" in buses


def test_assign_route():
    buses = {"Bus101": {"driver": "Mr. Sharma", "capacity": 50, "route": [], "students": []}}
    with patch("builtins.input", side_effect=["Bus101", "Stop A, Stop B"]):
        result = assign_route(buses)
    assert "Route assigned" in result
    assert buses["Bus101"]["route"] == ["Stop A", "Stop B"]


def test_allocate_student():
    buses = {"Bus101": {"driver": "Mr. Sharma", "capacity": 2, "route": [], "students": []}}
    students = {}

    with patch("builtins.input", side_effect=["S001", "Alice", "Bus101"]):
        result1 = allocate_student(buses, students)
    with patch("builtins.input", side_effect=["S002", "Bob", "Bus101"]):
        result2 = allocate_student(buses, students)
    with patch("builtins.input", side_effect=["S003", "Charlie", "Bus101"]):
        result3 = allocate_student(buses, students)

    assert "assigned" in result1
    assert "assigned" in result2
    assert "is full" in result3


def test_show_buses():
    buses = {"Bus101": {"driver": "Mr. Sharma", "capacity": 2, "route": ["Stop A"], "students": ["S001"]}}
    result = show_buses(buses)
    assert "Bus101" in result
    assert "Mr. Sharma" in result
    assert "1/2" in result
