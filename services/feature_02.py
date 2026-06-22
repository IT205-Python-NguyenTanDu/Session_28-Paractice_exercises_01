from models import Lecturer, AdmissionStaff, HybridManager

def display_employee_info(employees: list):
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

    print("\n--- THONG TIN NHAN SU HIEN TAI ---")
    print(f"Loai nhan su    : {employee_type.__name__}")
    print(f"To chuc         : {selected_employee.company_name}")
    print(f"Ma nhan su      : {selected_employee.employee_id}")
    print(f"Ho va ten       : {selected_employee.employee_name}")
    print(f"So gio lam viec : {selected_employee.working_hours} gio")

    if isinstance(selected_employee, HybridManager):
        print(f"So ca da day    : {selected_employee.teaching_slots} ca")
        print(f"Doanh so mang ve: {selected_employee.revenue_generated:,.0f} VND")

    elif isinstance(selected_employee, Lecturer):
        print(f"So ca da day    : {selected_employee.teaching_slots} ca")

    elif isinstance(selected_employee, AdmissionStaff):
        print(f"Chi tieu doanh so: {selected_employee.kpi_target:,.0f} VND")
        print(f"Doanh so mang ve : {selected_employee.revenue_generated:,.0f} VND")

    print(f"\n--- THU TU KE THUA MRO ({employee_type.__name__}) ---")
    for index, cls in enumerate(employee_type.__mro__):
        print(f"  {index}. {cls.__name__}")