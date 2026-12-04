```python
from typing import Dict, Any, Optional


class HRManagementSystem:
    """
    This is a class as personnel management system that implements functions such as adding, deleting, querying, and updating employees
    """

    def __init__(self) -> None:
        """
        Initialize the HRManagementSystem with an attribute employees, which is an empty dictionary.
        """
        self.employees: Dict[int, Dict[str, Any]] = {}

    def _get_employee(self, employee_id: int) -> Optional[Dict[str, Any]]:
        """
        Retrieve an employee's information by ID.
        :param employee_id: The employee's id, int.
        :return: The employee's information dict if found, otherwise None.
        """
        return self.employees.get(employee_id)

    def _create_employee_dict(self, name: str, position: str, department: str, salary: int) -> Dict[str, Any]:
        """
        Create a standardized employee dictionary.
        :param name: The employee's name.
        :param position: The employee's position.
        :param department: The employee's department.
        :param salary: The employee's salary.
        :return: A dictionary containing the employee's information.
        """
        return {
            'name': name,
            'position': position,
            'department': department,
            'salary': salary
        }

    def add_employee(self, employee_id: int, name: str, position: str, department: str, salary: int) -> bool:
        """
        Add a new employee to the HRManagementSystem.
        :param employee_id: The employee's id, int.
        :param name: The employee's name, str.
        :param position: The employee's position, str.
        :param department: The employee's department, str.
        :param salary: The employee's salary, int.
        :return: If the employee is already in the HRManagementSystem, returns False, otherwise, returns True.
        >>> hrManagementSystem = HRManagementSystem()
        >>> hrManagementSystem.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        True
        >>> hrManagementSystem.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        False
        """
        if employee_id in self.employees:
            return False
        self.employees[employee_id] = self._create_employee_dict(name, position, department, salary)
        return True

    def remove_employee(self, employee_id: int) -> bool:
        """
        Remove an employee from the HRManagementSystem.
        :param employee_id: The employee's id, int.
        :return: If the employee is already in the HRManagementSystem, returns True, otherwise, returns False.
        >>> hrManagementSystem = HRManagementSystem()
        >>> hrManagementSystem.employees = {1: {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}}
        >>> hrManagementSystem.remove_employee(1)
        True
        >>> hrManagementSystem.remove_employee(2)
        False
        """
        if employee_id in self.employees:
            del self.employees[employee_id]
            return True
        return False

    def update_employee(self, employee_id: int, employee_info: Dict[str, Any]) -> bool:
        """
        Update an employee's information in the HRManagementSystem.
        :param employee_id: The employee's id, int.
        :param employee_info: The employee's information, dict.
        :return: If the employee is already in the HRManagementSystem, returns True, otherwise, returns False.
        >>> hrManagementSystem = HRManagementSystem()
        >>> hrManagementSystem.employees = {1: {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}}
        >>> hrManagementSystem.update_employee(1, {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 20000})
        True
        >>> hrManagementSystem.update_employee(2, {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 20000})
        False
        """
        if employee_id in self.employees:
            self.employees[employee_id] = employee_info
            return True
        return False

    def get_employee(self, employee_id: int) -> Any:
        """
        Get an employee's information from the HRManagementSystem.
        :param employee_id: The employee's id, int.
        :return: If the employee is already in the HRManagementSystem, returns the employee's information, otherwise, returns False.
        >>> hrManagementSystem = HRManagementSystem()
        >>> hrManagementSystem.employees = {1: {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}}
        >>> hrManagementSystem.get_employee(1)
        {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}
        >>> hrManagementSystem.get_employee(2)
        False
        """
        employee = self._get_employee(employee_id)
        return employee if employee is not None else False

    def list_employees(self) -> Dict[int, Dict[str, Any]]:
        """
        List all employees' information in the HRManagementSystem.
        :return: A list of all employees' information, dict.
        >>> hrManagementSystem = HRManagementSystem()
        >>> hrManagementSystem.employees = {1: {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}}
        >>> hrManagementSystem.list_employees()
        {1: {'employee_ID': 1, 'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}}
        """
        return {
            emp_id: {'employee_ID': emp_id, **info}
            for emp_id, info in self.employees.items()
        }
```