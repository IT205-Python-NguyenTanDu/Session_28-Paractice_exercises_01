from models import Lecturer, AdmissionStaff, HybridManager

def display_salary_details(employees: list):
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
    employee_type = type(selected_employee)
    base_salary = selected_employee.base_salary_rate
    working_hours = selected_employee.working_hours
    base_pay = working_hours * base_salary
    total_salary = selected_employee.calculate_salary()
    allowance = total_salary - base_pay

    print("\n--- CHI TIET QUY LUONG NHAN SU ---")
    print(f"Nhan su         : {selected_employee.employee_name} (Loai: {employee_type.__name__})")
    print(f"Muc luong co so : {base_salary:,.0f} VND")
    print(f"So gio lam viec : {working_hours} gio")
    print(f"Luong cung tinh theo gio: {base_pay:,.0f} VND")

    if isinstance(selected_employee, HybridManager):
        print(f"Phu cap ca day + Hoa hong tuyen sinh tich hop: {allowance:,.0f} VND")
    elif isinstance(selected_employee, Lecturer):
        print(f"Phu cap ca day ({selected_employee.teaching_slots} ca): {allowance:,.0f} VND")
    elif isinstance(selected_employee, AdmissionStaff):
        print(f"Hoa hong doanh so (5%): {allowance:,.0f} VND")

    print(f"Tong luong thuc nhan thang nay: {total_salary:,.0f} VND")