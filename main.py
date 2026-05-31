registration_vote = int(input("Nhập vào số lượng phiếu đăng kí:"))
if registration_vote <=0 :
    print("Số lượng phiếu đăng ký không hợp lệ")
else:

    for i in range(0,registration_vote):
        print(f"Phiếu thứ {i+1}:")
        registration  = input("Nhập thông tin (Họ tên | Tên khóa học | Mã học viên | Email): ")
        information = registration.split("|")
        if len(information)!=4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
        full_name = information[0].strip().title()
        course = information[1].strip().title()
        id = information[2].strip().upper()
        email = information[3].strip().lower()
        if len(id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        if email.find("@") == -1:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {full_name}")
        print(f"Khóa học: {course}")
        print(f"Mã học viên: {id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {id}_{course.upper().replace(' ','-')}")
        





'''
# THIẾT KẾ THUẬT TOÁN (PSEUDOCODE)

Bắt đầu

Nhập registration_vote

Nếu registration_vote <= 0
In "Số lượng phiếu đăng ký không hợp lệ"
Ngược lại
Lặp từ 1 đến registration_vote

```
    Nhập registration

    information = registration.split("|")

    Nếu số phần tử của information khác 4
        In "Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này"
        Tiếp tục vòng lặp

    Chuẩn hóa dữ liệu:
        full_name = strip + title
        course = strip + title
        student_id = strip + upper
        email = strip + lower

    Nếu độ dài student_id < 5
        In "Mã học viên không hợp lệ. Bỏ qua phiếu này"
        Tiếp tục vòng lặp

    Nếu email không chứa "@"
        In "Email không hợp lệ. Bỏ qua phiếu này"
        Tiếp tục vòng lặp

    confirm_code = student_id + "_" + course.upper().replace(" ", "-")

    In thông tin đã chuẩn hóa
```

Kết thúc


'''