class VietcombankCorporateService:
    def transfer_salary(self, employee, amount: float):
        print(f"[Vietcombank] Dang xu ly giao dich...")
        print(f"[Vietcombank] Chuyen khoan thanh cong {amount:,.0f} VND den {employee.employee_name} ({employee.employee_id})")

class TechcombankCorporateService:
    def transfer_salary(self, employee, amount: float):
        print(f"[Techcombank] Dang xu ly giao dich...")
        print(f"[Techcombank] Chuyen khoan thanh cong {amount:,.0f} VND den {employee.employee_name} ({employee.employee_id})")

def execute_payroll(payment_service, employee, amount: float):
    if not hasattr(payment_service, "transfer_salary"):
        raise TypeError(f"Cong thanh toan '{type(payment_service).__name__}' khong ho tro transfer_salary!")
    payment_service.transfer_salary(employee, amount)

def run_payroll_service(employees: list):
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
    salary = selected_employee.calculate_salary()

    print("\n--- CHON CONG THANH TOAN ---")
    print("1. Vietcombank Corporate Service")
    print("2. Techcombank Corporate Service")

    while True:
        bank_choice = input("Chon cong thanh toan (1-2): ")
        match bank_choice:
            case "1":
                payment_service = VietcombankCorporateService()
                break
            case "2":
                payment_service = TechcombankCorporateService()
                break
            case _:
                print("Lua chon khong hop le. Vui long chon lai!")
                continue

    print("\n--- GIAI NGAN LUONG ---")
    execute_payroll(payment_service, selected_employee, salary)