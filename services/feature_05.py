def compare_and_merge_hours(employees: list):
    if len(employees) < 2:
        print("Can it nhat 2 nhan su de thuc hien so sanh. Vui long tuyen dung them!")
        return

    print("\n--- DANH SACH NHAN SU ---")
    for index, employee in enumerate(employees, 1):
        print(f"{index}. [{type(employee).__name__}] {employee.employee_id} - {employee.employee_name} (Gio cong: {employee.working_hours} gio)")

    while True:
        try:
            choice_a = int(input(f"\nChon nhan su A (1-{len(employees)}): "))
            if not 1 <= choice_a <= len(employees):
                raise ValueError("So thu tu khong hop le!")
        except ValueError as e:
            print(f"{e}. Vui long nhap lai")
            continue
        else:
            break

    while True:
        try:
            choice_b = int(input(f"Chon nhan su B (1-{len(employees)}): "))
            if not 1 <= choice_b <= len(employees):
                raise ValueError("So thu tu khong hop le!")
            if choice_b == choice_a:
                raise ValueError("Nhan su B phai khac nhan su A!")
        except ValueError as e:
            print(f"{e}. Vui long nhap lai")
            continue
        else:
            break

    employee_a = employees[choice_a - 1]
    employee_b = employees[choice_b - 1]

    print("\n--- DONG BO & SO SANH GIO CONG (OPERATOR OVERLOADING) ---")
    print(f"Nhan su hien tai (A): {employee_a.employee_name} (Gio cong: {employee_a.working_hours} gio)")
    print(f"Nhan su doi ung  (B): {employee_b.employee_name} (Gio cong: {employee_b.working_hours} gio)")

    if employee_a < employee_b:
        result_lt = "IT HON"
    elif employee_a.working_hours == employee_b.working_hours:
        result_lt = "BANG"
    else:
        result_lt = "NHIEU HON"

    total_hours = employee_a + employee_b

    print(f"[Ket qua So sanh (__lt__)]: Gio cong cong hien cua nhan su A {result_lt} nhan su B.")
    print(f"[Ket qua Tong hop (__add__)]: Tong so gio lam viec cua ca 2 nhan su la: {total_hours} gio.")