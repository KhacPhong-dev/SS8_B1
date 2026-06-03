username = ""
title_video = ""
description = ""
hashtags = ""

while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tài khoản TikTok")
    print("3. Kiểm tra hashtag")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice == 1:
        username = input("Tên tài khoản: ")

        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        title_video = input("Tiêu đề video: ")
        description = input("Mô tả video: ")

        if description.strip() == "":
            print("Mô tả video không được rỗng")
            continue

        hashtags = input("Nhập hashtag (cách nhau bằng dấu phẩy): ")

        print("\n===== BÁO CÁO =====")
        print("Tên tài khoản:", username.strip())
        print("Tiêu đề:", title_video.strip().title())
        print("Mô tả:", description.strip())
        print("Độ dài mô tả:", len(description.strip()))
        print("Số từ:", len(description.strip().split()))
        print("Danh sách hashtag:", hashtags.strip())

        if hashtags.strip() == "":
            print("Số lượng hashtag: 0")
        else:
            print("Số lượng hashtag:", len(hashtags.split(",")))

        print("Mô tả chữ thường:", description.lower())
        print("Mô tả chữ hoa:", description.upper())

    elif choice == 2:
        if username.strip() == "":
            print("Chưa có dữ liệu tài khoản")
        else:
            print("Tên ban đầu:", username)
            print("Tên chuẩn hóa:", "@" + username.strip().lower())

    elif choice == 3:
        tag = input("Nhập hashtag: ").strip()

        if tag == "":
            print("Hashtag không được rỗng")
        elif not tag.startswith("#"):
            print("Hashtag phải bắt đầu bằng #")
        elif len(tag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")
        elif " " in tag:
            print("Hashtag không được chứa khoảng trắng")
        else:
            hop_le = True

            for i in tag[1:]:
                if not (i.isalnum() or i == "_"):
                    hop_le = False

            if hop_le:
                print("Hashtag hợp lệ")
                if hashtags == "":
                    hashtags = tag
                else:
                    hashtags += "," + tag
            else:
                print("Hashtag chỉ được chứa chữ, số hoặc dấu gạch dưới")

    elif choice == 4:
        if description.strip() == "":
            print("Chưa có mô tả video")
        else:
            keyword = input("Từ khóa cần tìm: ")
            new_keyword = input("Từ khóa thay thế: ")

            if keyword in description:
                print("Số lần xuất hiện:", description.count(keyword))
                description = description.replace(keyword, new_keyword)
                print("Mô tả sau thay thế:", description)
            else:
                print("Không tìm thấy từ khóa")

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")