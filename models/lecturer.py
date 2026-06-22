from models.base_employee import BaseEmployee
class Lecturer(BaseEmployee):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.teaching_slots = 0
    def calculate_salary(self):
        lecturer_salaries = (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)
        return lecturer_salaries

    def update_kpi(self, progress):
        print(f"Đạt {progress}% KPI")

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2.0)