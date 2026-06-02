username = ""
title = ""
description = ""
hashtags = []

while True:
    print("\n--- HỆ THỐNG KIỂM DUYỆT TIKTOK ---")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")
    print("---------------------------------")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại từ 1 đến 5.")
        continue

    if choice == "1":
        username = input("Nhập tên tài khoản: ")
        title = input("Nhập tiêu đề video: ")
        description = input("Nhập mô tả video: ")
        hashtags_raw = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

        if username.strip() == "":
            print("Tên tài khoản không được rỗng!")
            continue

        if description.strip() == "":
            print("Mô tả video không được rỗng!")
            continue

        hashtags = []
        if hashtags_raw.strip() != "":
            temp_list = hashtags_raw.split(",")
            for tag in temp_list:
                if tag.strip() != "":
                    hashtags.append(tag.strip())

        print("\nBÁO CÁO THỐNG KÊ:")
        print("-> Tên tài khoản:", username.strip())
        print("-> Tiêu đề chuẩn hóa:", title.strip().title())
        print("-> Mô tả chuẩn hóa:", description.strip())
        print("-> Độ dài mô tả:", len(description.strip()), "ký tự")
        
        word_count = len(description.split())
        print("-> Số lượng từ trong mô tả:", word_count, "từ")
        print("-> Danh sách hashtag:", hashtags)
        print("-> Số lượng hashtag:", len(hashtags))
        print("-> Mô tả chữ thường:", description.lower())
        print("-> Mô tả chữ hoa:", description.upper())

    elif choice == "2":
        if username == "":
            print("Bạn chưa nhập dữ liệu! Vui lòng chọn chức năng 1 trước.")
        else:
            normalized_username = "@" + username.strip().lower()
            print("Tên tài khoản ban đầu:", username)
            print("Tên tài khoản sau chuẩn hóa:", normalized_username)

    elif choice == "3":
        new_hashtag = input("Nhập một hashtag mới để kiểm tra: ")

        if new_hashtag.strip() == "":
            print("Lỗi: Hashtag không được rỗng!")
        elif not new_hashtag.startswith("#"):
            print("Lỗi: Hashtag phải bắt đầu bằng ký tự #!")
        elif " " in new_hashtag:
            print("Lỗi: Hashtag không được chứa khoảng trắng!")
        elif len(new_hashtag) < 2:
            print("Lỗi: Hashtag phải có ít nhất 2 ký tự!")
        else:
            print("Hashtag hợp lệ!")
            hashtags.append(new_hashtag)
            print("Danh sách hashtag hiện tại:", hashtags)

    elif choice == "4":
        if description == "":
            print("Bạn chưa nhập dữ liệu! Vui lòng chọn chức năng 1 trước.")
        else:
            search_term = input("Nhập từ khóa cần tìm: ")
            replace_term = input("Nhập từ khóa thay thế: ")

            if search_term in description:
                match_count = description.count(search_term)
                description = description.replace(search_term, replace_term)
                
                print("Thay thế thành công!")
                print("-> Số lần xuất hiện:", match_count)
                print("-> Mô tả mới:", description)
            else:
                print("Không tìm thấy từ khóa này trong mô tả!")

    elif choice == "5":
        print("Thoát chương trình thành công!")
        break