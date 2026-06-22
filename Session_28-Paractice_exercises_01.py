from services.feature_01 import run_recruitment_service
from services.feature_02 import display_employee_info
from services.feature_03 import update_kpi_and_worklog
from services.feature_04 import display_salary_details
from services.feature_05 import compare_and_merge_hours
from services.feature_06 import run_payroll_service

menu_title = "RIKKEI EDUCATION HR SIMULATOR PRO"
menu = [
    "Tuyen dung nhan su moi (Chon loai hop dong nhan su)",
    "Xem thong tin & Kiem tra thu tu ke thua (MRO)",
    "Ghi nhan cong nhat & Cap nhat KPI (Tinh da hinh)",
    "Tong hop quy luong va ngan sach chi tra",
    "Kiem tra gop du lieu & So sanh hieu suat (Overloading)",
    "Giai ngan luong qua Cong thanh toan doi tac (Duck typing)",
    "Thoat chuong trinh"
]
width = max(len(menu_title), max(len(f"{i}. {opt}") for i, opt in enumerate(menu, 1)))

employees = []

def main():
    while True:
        print(menu_title.center(width, "="))
        for order, option in enumerate(menu, 1):
            print(f"{order}. {option}")
        print("=" * width)
        choice = input("Chon chuc nang (1-7): ")
        match choice:
            case "1":
                run_recruitment_service(employees)
            case "2":
                display_employee_info(employees)
            case "3":
                update_kpi_and_worklog(employees)
            case "4":
                display_salary_details(employees)
            case "5":
                compare_and_merge_hours(employees)
            case "6":
                run_payroll_service(employees)
            case "7":
                print("Cam on da su dung he thong Quan ly Nhan su Rikkei Education Pro!")
                break
            case _:
                print("Lua chon khong hop le! Vui long chon lai!")

if __name__ == "__main__":
    main()