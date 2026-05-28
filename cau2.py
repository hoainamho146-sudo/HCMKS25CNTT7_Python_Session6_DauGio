password = 123456
check_count = 0
for i in range(1,4):
    input_password = int(input("Nhập mật khẩu:"))
    if (input_password == password):
        print("Đăng nhập thành công!")
        flag = 1
    else:
        print("Mật khẩu sai, vui lòng nhập lại")
if (flag == 0):
    print("Tài khoản đã bị khóa!")
