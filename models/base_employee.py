from __future__ import annotations
from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000
    def __init__(self,employee_id, employee_name,**kwargs):
        self.employee_id = self.validate_employee_code(employee_id)
        self.employee_name = employee_name

        super().__init__(**kwargs)
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_working_hours(self, value):
        if not isinstance(value, float):
            raise TypeError(f"Giá trị phải là số, giá trị nhập vào {value} kiểu dữ liệu là {type(value).__name__}")
        if value < 0:
            raise ValueError("Số giờ làm việc phải lớn hơn không!")

        self.__working_hours += value

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other: BaseEmployee):
        if not isinstance(other, BaseEmployee):
            raise TypeError(f"Không thể công giá trị {other} với kiểu '{type(other).__name__}'")
        return self.working_hours + other.working_hours

    def __lt__(self, other: BaseEmployee):
        if not isinstance(other, BaseEmployee):
            raise TypeError(f"Không thể so sánh giá trị {other} với kiểu '{type(other).__name__}'")
        return  self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        if not isinstance(emp_code,str):
            raise TypeError(f"Mã nhân viên không hợp lệ với {emp_code}: '{type(emp_code).__name__}'")
        if not emp_code.startswith("RKE"):
            raise SyntaxError(f"Mã nhân viên không bắt đầu bằng 'RKE', mã nhập vào {emp_code}")
        if len(emp_code) != 10:
            raise ValueError(f"Độ dài mã nhân viên không đủ 10, mã nhập vào là {emp_code}")
        return emp_code

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        if not isinstance(new_rate, int):
            raise TypeError("Lương cơ bản phải là số!")
        if new_rate <= 0:
            raise ValueError("Lương cơ bản phải lớn hơn 0!")
        cls.base_salary_rate = new_rate

