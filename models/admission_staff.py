from models.base_employee import BaseEmployee

class AdmissionStaff(BaseEmployee):
    def __init__(self, kpi_target, **kwargs):
        self.kpi_target = kpi_target
        super().__init__(**kwargs)
        self.revenue_generated = 0
    def calculate_salary(self):
        recruitment_salary = (self.working_hours * self.base_salary_rate) + (self.revenue_generated*0.05)
        return recruitment_salary
    def update_kpi(self, progress):
        self.revenue_generated += progress