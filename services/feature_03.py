from models import Lecturer, AdmissionStaff, HybridManager

def update_kpi_and_worklog(employees: list):
    if not employees:
        print("Chua co nhan su nao duoc tao. Vui long tuyen dung truoc!")
        return

    print("\n--- DANH SACH NHAN SU ---")
    for index, employee in enumerate(employees, 1):
        print(f"{index}. [{type(employee).__name__}] {employee.employee_id} - {employee.employee_name}")

    while True:
        try:
            choice = int(input(f"\nChon nhan su (1-{len(employees)}): "))
            if not 1 <= choice <= len(employees):
                raise ValueError("So thu tu khong hop le!")
        except ValueError as e:
            print(f"{e}. Vui long nhap lai")
            continue
        else:
            break

    selected_employee = employees[choice - 1]

    print("\n--- GHI NHAN CONG NHAT & HIEU SUAT ---")
    print("1. Ghi nhan tham gia dung lop (Chi danh cho Giang vien/Hybrid)")
    print("2. Cap nhat tien do KPI / Doanh so")

    while True:
        task_choice = input("Chon tac vu (1-2): ")
        match task_choice:
            case "1":
                if not isinstance(selected_employee, (Lecturer, HybridManager)):
                    print("Chuc nang nay chi danh cho Giang vien hoac Hybrid Manager!")
                    break
                selected_employee.conduct_class()
                print("Ghi nhan thanh cong! Thay/Co da hoan thanh them 1 ca day.")
                print(f"So ca day hien tai: {selected_employee.teaching_slots} ca.")
                print(f"So gio lam viec tich luy: +2 gio.")
                break
            case "2":
                if not isinstance(selected_employee, (AdmissionStaff, HybridManager)):
                    print("Chuc nang nay chi danh cho Nhan vien Tuyen sinh hoac Hybrid Manager!")
                    break
                while True:
                    try:
                        progress = float(input("Nhap gia tri doanh so hop dong moi mang ve: "))
                        if progress < 0:
                            raise ValueError("Doanh so khong duoc am!")
                    except ValueError as e:
                        print(f"{e}. Vui long nhap lai")
                        continue
                    else:
                        break
                selected_employee.update_kpi(progress)
                print("Cap nhat KPI thanh cong!")
                print(f"Doanh so tich luy moi: {selected_employee.revenue_generated:,.0f} VND.")
                break
            case _:
                print("Lua chon khong hop le. Vui long chon lai!")
                continue