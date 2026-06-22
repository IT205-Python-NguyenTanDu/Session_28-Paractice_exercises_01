from models import Lecturer, AdmissionStaff, HybridManager

menu_title_feature_1 = "CHON CHUC NANG NHAN SU KHOI TAO"
menu_feature_1 = [
    "Lecturer (Giang vien chuyen trach)",
    "AdmissionStaff (Nhan vien tuyen sinh)",
    "Hybrid Manager (Quan ly kiem Giang day)",
    "Quay lai"
]
width_feature_1 = max(len(menu_title_feature_1), max(len(f"{i}. {opt}") for i, opt in enumerate(menu_feature_1, 1)))

def input_kpi_target() -> int:
    kpi_target = None
    while True:
        try:
            kpi_target = int(input("Nhap chi tieu doanh so: "))
            if kpi_target < 0:
                raise ValueError("Chi tieu doanh so khong duoc am!")
        except ValueError as e:
            print(f"{e}. Vui long nhap lai")
            continue
        else:
            return kpi_target

def recruit_without_kpi(employee_type: type, employees: list):
    while True:
        try:
            employee_id = input("Nhap ma nhan su 10 ky tu: ").upper()
            employee_name = input("Nhap ho va ten: ").title()
            new_employee = employee_type(
                employee_id=employee_id,
                employee_name=employee_name
            )
        except (TypeError, SyntaxError, ValueError) as e:
            print(f"{e}. Vui long nhap lai")
            continue
        else:
            print("Tuyen dung Giang vien thanh cong!")
            print(f"Ten nhan su: {new_employee.employee_name}")
            employees.append(new_employee)
            break

def recruit_with_kpi(employee_type: type, employees: list):
    while True:
        try:
            employee_id = input("Nhap ma nhan su 10 ky tu: ").upper()
            employee_name = input("Nhap ho va ten: ").title()
            kpi_target = input_kpi_target()
            new_employee = employee_type(
                employee_id=employee_id,
                employee_name=employee_name,
                kpi_target=kpi_target
            )
        except (TypeError, SyntaxError, ValueError) as e:
            print(f"{e}. Vui long nhap lai")
            continue
        else:
            print("Tuyen dung Nhan vien thanh cong!")
            print(f"Ten nhan su: {new_employee.employee_name}")
            employees.append(new_employee)
            break

def run_recruitment_service(employees: list):
    while True:
        print(menu_title_feature_1.center(width_feature_1, "-"))
        for order, option in enumerate(menu_feature_1, 1):
            print(f"{order}. {option}")

        personal_choice = input("Chon loai nhan su (1-4): ")
        match personal_choice:
            case "1":
                recruit_without_kpi(Lecturer, employees)
            case "2":
                recruit_with_kpi(AdmissionStaff, employees)
            case "3":
                recruit_with_kpi(HybridManager, employees)
            case "4":
                break
            case _:
                print("Lua chon khong hop le!")