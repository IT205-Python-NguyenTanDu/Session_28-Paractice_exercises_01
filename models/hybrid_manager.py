from models.lecturer import Lecturer
from models.admission_staff import AdmissionStaff

class HybridManager(Lecturer,AdmissionStaff):
    def __init__(self, **kwagrs):
        super().__init__(**kwagrs)

    def calculate_salary(self):
        lecture_salary = Lecturer.calculate_salary(self)
        admissionstaff_salary = AdmissionStaff.calculate_salary(self)
        return lecture_salary + admissionstaff_salary
    def update_kpi(self, progress):
        Lecturer.update_kpi(self, progress)
        AdmissionStaff.update_kpi(self, progress)