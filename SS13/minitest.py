emp_list = [
    {
        'emp_id': 101,
        'emp_name': 'Phung Duy Dat',
        'salary': 15.5
    }
]

next_id = 102

menu = '''
=========================================
     QUẢN LÝ NHÂN SỰ - STAFF MANAGER
=========================================
1. Thêm nhân viên mới
2. Danh sách nhân viên
3. Tìm kiếm nhân viên (theo mã)
4. Xóa nhân viên khỏi hệ thống
5. Thoát chương trình
=========================================
'''

while True:
    print(menu)
    choice = input('Mời bạn nhập chức năng 1-5: ')
    if not choice.isdigit():
        print('Lỗi! Vui lòng nhập số từ 1-5.')
        continue
    choice = int(choice)
    match choice:

        case 1:
            print('=== THÊM NHÂN VIÊN MỚI ===')
            while True:
                new_name = input('Nhập tên nhân viên: ').strip()

                if not new_name:
                    print('Lỗi! Tên không được để trống.')
                    continue
                break

            while True:
                salary = input('Nhập mức lương: ').strip()
                try:
                    salary = float(salary)

                    if salary <= 0:
                        print('Lỗi! Lương phải lớn hơn 0.')
                        continue

                    break
                except ValueError:
                    print('Lỗi! Lương phải là số.')

            new_emp = {
                'emp_id': next_id,
                'emp_name': new_name,
                'salary': salary
            }

            emp_list.append(new_emp)

            print(f'Thêm nhân viên thành công! ID: {next_id}')

            next_id += 1

        case 2:
            print('=== DANH SÁCH NHÂN VIÊN ===')

            if not emp_list:
                print('Chưa có dữ liệu nhân sự!')
            else:
                print(f'{"ID":<10}{"TÊN NHÂN VIÊN":<30}{"LƯƠNG"}')
                print('-' * 55)

                for emp in emp_list:
                    print(
                        f'{emp["emp_id"]:<10}'
                        f'{emp["emp_name"]:<30}'
                        f'{emp["salary"]}'
                    )

        case 3:
            print('=== TÌM KIẾM NHÂN VIÊN ===')
            search_id = input('Nhập ID cần tìm: ')

            if not search_id.isdigit():
                print('ID không hợp lệ!')
                continue

            search_id = int(search_id)
            found = False

            for emp in emp_list:
                if emp['emp_id'] == search_id:
                    print('Thông tin nhân viên:')
                    print(emp)
                    found = True
                    break

            if not found:
                print(f'Không tìm thấy nhân viên có ID {search_id}!')

        case 4:
            print('=== XÓA NHÂN VIÊN ===')
            delete_id = input('Nhập ID cần xóa: ')
            if not delete_id.isdigit():
                print('ID không hợp lệ!')
                continue

            delete_id = int(delete_id)
            found = False

            for emp in emp_list:
                if emp['emp_id'] == delete_id:
                    emp_list.remove(emp)
                    print(f'Đã xóa nhân viên ID {delete_id} thành công!')
                    found = True
                    break
            if not found:
                print('Không tìm thấy nhân viên để xóa!')

        case 5:
            print('Chào tạm biệt!')
            break

        case _:
            print('Lỗi! Chỉ được nhập từ 1-5.')