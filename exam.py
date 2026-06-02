employee_list = []
while True:
    print(
        """
QUẢN LÝ NHÂN SỰ - STAFF MANAGER
1. Thêm nhân viên mới
2. Danh sách nhân viên
3. Tìm kiêm nhân viên (theo mã)
4. Xóa nhân viên khỏi hệ thông
5. Thoát chương trình
"""
    )
    choice  = input("Nhap lua chon cua ban: ")
    if not choice.isdigit():
        print("Nhap lua chon la so 1-5, vui long nhap lai")
        continue
    choice = int(choice)
    
    match choice:
        case 1:
            if len(employee_list) == 0:
                employee_id = 101
            else:
                for e in employee_list:
                    employee_id = e["id"] + 1

            while True:
                employee_name = input("Nhap ten nhan vien moi: " )
                if employee_name == "":
                    print("Ten nhan vien khong duoc de trong, nhap lai")
                    continue
                break

            while True:
                employee_salary = input("Nhap muc luong: ")
                if not employee_salary.isdigit() or employee_salary == "":
                    print("Muc luong khong hop le, nhap lai")
                    continue
                employee_salary = float(employee_salary)
                if employee_salary <= 0 :
                    print("Muc luong khogn hop le, nhap lai")
                break
            employee_list.append(
                {
                    'id': employee_id,
                    'name': employee_name,
                    'salary': employee_salary
                }
            )
            print(f"Them nhan vien thanh cong! ID: {employee_id}")

        case 2:
            if len(employee_list) == 0:
                print("Chua co du lieu nhan su")
            else:
                print(f"{'ID':<5} | {'TEN NHAN VIEN':<15} | {'MUC LUONG'}")
                print("-"*35)
                for index, employee in enumerate(employee_list, start= 101):
                    print(f"{index:<5} | {employee["name"]:<15} | {employee["salary"]}")

        case 3:
            while True:
                search_id = input("Nhap id can tim: ")
                if not search_id.isdigit():
                    print("Vui long nhap id la so")
                    continue
                search_id = int(search_id)
                break

            for e in employee_list:
                if e["id"] == search_id:
                    print(e)
                    break
            else:
                print(f"Khong tim thay nhan vien co ID: {search_id}")

        case 4:
            while True:
                del_id = input("Nhap id can tim: ")
                if not del_id.isdigit():
                    print("Vui long nhap id la so")
                    continue
                del_id = int(del_id)
                break

            for e in employee_list:
                if e["id"] == del_id:
                    employee_list.remove(e)
                    print(f"Da xoa nhan vien co ID {e["id"]} thanh cong")
                    break
            else: 
                print(f"Khong tim thay nhan vien co ID: {del_id}")

        case 5:
            print("Thoat chuong trinh")
            break

        case _:
            print("Lua chon khogn hop le!")

