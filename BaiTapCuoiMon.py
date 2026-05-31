danh_sach_cau_thu = [
    {
        "ma_ct": "CR7",
        "ten_ct": "Ronaldo",
        "so_tran": 20,
        "ban_thang": 15,
        "kien_tao": 5,
        "diem_thanh_tich": 35,
        "danh_hieu": "Bạc"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ CẦU THỦ BÓNG ĐÁ =====")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê cầu thủ theo danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị danh sách cầu thủ có danh hiệu cao nhất và thấp nhất")
    print("10. Thoát chương trình")
    print("==================================================")
    
    lua_chon_chuoi = input("Nhập lựa chọn của bạn (1-10): ").strip()

    if not lua_chon_chuoi.isdigit() or int(lua_chon_chuoi) < 1 or int(lua_chon_chuoi) > 10:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại số từ 1 đến 10!")
        continue

    lua_chon = int(lua_chon_chuoi)

    match lua_chon:
        case 1:
            print("\nDanh sách cầu thủ hiện tại:")
            if len(danh_sach_cau_thu) == 0:
                print("Danh sách cầu thủ hiện đang trống.")
            else:
                for index, cau_thu in enumerate(danh_sach_cau_thu, start=1):
                    print(f"{index}. Mã CT: {cau_thu['ma_ct']} | Tên: {cau_thu['ten_ct']} | Số trận: {cau_thu['so_tran']} | Bàn thắng: {cau_thu['ban_thang']} | Kiến tạo: {cau_thu['kien_tao']} | Điểm thành tích: {cau_thu['diem_thanh_tich']} | Danh hiệu: {cau_thu['danh_hieu']}")

        case 2:
            print("\n--- THÊM MỚI CẦU THỦ ---")
            ma_ct = input("Nhập mã cầu thủ: ").strip().upper()
            ten_ct = input("Nhập tên cầu thủ: ").strip()
            
            str_so_tran = input("Nhập số trận đã chơi: ").strip()
            str_ban_thang = input("Nhập số bàn thắng: ").strip()
            str_kien_tao = input("Nhập số kiến tạo: ").strip()
            
            if not (str_so_tran.isdigit() and str_ban_thang.isdigit() and str_kien_tao.isdigit()):
                print("Số trận, bàn thắng và kiến tạo phải là số nguyên dương!")
                continue
                
            so_tran = int(str_so_tran)
            ban_thang = int(str_ban_thang)
            kien_tao = int(str_kien_tao)

            if any(ct["ma_ct"] == ma_ct for ct in danh_sach_cau_thu):
                print("Mã cầu thủ đã tồn tại. Vui lòng nhập lại.")
                continue

            diem_thanh_tich = (ban_thang * 2) + kien_tao
            if diem_thanh_tich > 40:
                danh_hieu = "Vàng"
            elif diem_thanh_tich > 20:
                danh_hieu = "Bạc"
            else:
                danh_hieu = "Đồng"

            cau_thu_moi = {
                "ma_ct": ma_ct,
                "ten_ct": ten_ct,
                "so_tran": so_tran,
                "ban_thang": ban_thang,
                "kien_tao": kien_tao,
                "diem_thanh_tich": diem_thanh_tich,
                "danh_hieu": danh_hieu
            }
            danh_sach_cau_thu.append(cau_thu_moi)
            print("Thêm cầu thủ thành công!")

        case 3:
            print("\n--- CẬP NHẬT THÔNG TIN CẦU THỦ ---")
            ma_ct = input("Nhập mã cầu thủ cần cập nhật: ").strip().upper()
            cau_thu_can_cap_nhat = next((ct for ct in danh_sach_cau_thu if ct["ma_ct"] == ma_ct), None)
            
            if cau_thu_can_cap_nhat is None:
                print("Không tìm thấy cầu thủ với mã đã nhập. Vui lòng thử lại.")
                continue

            str_ban_thang = input("Nhập số bàn thắng mới: ").strip()
            str_kien_tao = input("Nhập số kiến tạo mới: ").strip()
            
            if not (str_ban_thang.isdigit() and str_kien_tao.isdigit()):
                print("Số bàn thắng và kiến tạo phải là số nguyên!")
                continue

            ban_thang_moi = int(str_ban_thang)
            kien_tao_moi = int(str_kien_tao)

            cau_thu_can_cap_nhat["ban_thang"] = ban_thang_moi
            cau_thu_can_cap_nhat["kien_tao"] = kien_tao_moi
            cau_thu_can_cap_nhat["diem_thanh_tich"] = (ban_thang_moi * 2) + kien_tao_moi
            
            if cau_thu_can_cap_nhat["diem_thanh_tich"] > 40:
                cau_thu_can_cap_nhat["danh_hieu"] = "Vàng"
            elif cau_thu_can_cap_nhat["diem_thanh_tich"] > 20:
                cau_thu_can_cap_nhat["danh_hieu"] = "Bạc"
            else:
                cau_thu_can_cap_nhat["danh_hieu"] = "Đồng"
            print("Cập nhật cầu thủ thành công!")

        case 4:
            ma_ct = input("Nhập mã cầu thủ cần xóa: ").strip().upper()
            cau_thu_can_xoa = next((ct for ct in danh_sach_cau_thu if ct["ma_ct"] == ma_ct), None)
            if cau_thu_can_xoa is None:
                print("Không tìm thấy cầu thủ với mã đã nhập. Vui lòng thử lại.")
                continue

            xac_nhan = input(f"Bạn có chắc muốn xóa cầu thủ {cau_thu_can_xoa['ten_ct']}? (y/n): ").strip().lower()
            if xac_nhan == 'y':
                danh_sach_cau_thu.remove(cau_thu_can_xoa)
                print("Xóa cầu thủ thành công!")
            else:
                print("Hủy xóa cầu thủ.")

        case 5:
            tu_khoa = input("Nhập tên hoặc mã cầu thủ cần tìm: ").strip().lower()
            ket_qua_tim_kiem = [ct for ct in danh_sach_cau_thu if tu_khoa in ct["ten_ct"].lower() or tu_khoa in ct["ma_ct"].lower()]
            if len(ket_qua_tim_kiem) == 0:
                print("Không tìm thấy cầu thủ nào phù hợp với từ khóa đã nhập.")
            else:
                print("Kết quả tìm kiếm:")
                for index, cau_thu in enumerate(ket_qua_tim_kiem, start=1):
                    print(f"{index}. Mã CT: {cau_thu['ma_ct']} | Tên: {cau_thu['ten_ct']} | Số trận: {cau_thu['so_tran']} | Bàn thắng: {cau_thu['ban_thang']} | Kiến tạo: {cau_thu['kien_tao']} | Điểm thành tích: {cau_thu['diem_thanh_tich']} | Danh hiệu: {cau_thu['danh_hieu']}")

        case 6:
            print("\nChọn tiêu chí sắp xếp:")
            print("1. Điểm thành tích giảm dần")
            print("2. Bàn thắng giảm dần")
            tieu_chi_sap_xep = input("Nhập lựa chọn của bạn: ").strip()
            if tieu_chi_sap_xep == "1":
                danh_sach_cau_thu.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
                print("Danh sách cầu thủ đã được sắp xếp theo điểm thành tích giảm dần.")
            elif tieu_chi_sap_xep == "2":
                danh_sach_cau_thu.sort(key=lambda x: x["ban_thang"], reverse=True)
                print("Danh sách cầu thủ đã được sắp xếp theo số bàn thắng giảm dần.")
            else:
                print("Lựa chọn không hợp lệ. Vui lòng thử lại.")

        case 7:
            danh_hieu_nhap = input("Nhập danh hiệu cần thống kê (Vàng/Bạc/Đồng): ").strip().capitalize()
            if danh_hieu_nhap not in ["Vàng", "Bạc", "Đồng"]:
                print("Danh hiệu không hợp lệ. Vui lòng nhập lại.")
                continue

            so_luong = sum(1 for ct in danh_sach_cau_thu if ct["danh_hieu"] == danh_hieu_nhap)
            print(f"Số lượng cầu thủ đạt danh hiệu {danh_hieu_nhap}: {so_luong}")

        case 8:
            thong_ke = {"Vàng": 0, "Bạc": 0, "Đồng": 0}
            for ct in danh_sach_cau_thu:
                if ct["danh_hieu"] in thong_ke:
                    thong_ke[ct["danh_hieu"]] += 1

            print("\nThống kê số lượng cầu thủ theo danh hiệu:")
            for danh_hieu_ten, so_luong_dem in thong_ke.items():
                print(f"- {danh_hieu_ten}: {so_luong_dem}")

        case 9:
            if len(danh_sach_cau_thu) == 0:
                print("Danh sách cầu thủ hiện đang trống.")
                continue

            trong_so_danh_hieu = {"Vàng": 3, "Bạc": 2, "Đồng": 1}

            max_val = max(trong_so_danh_hieu[ct["danh_hieu"]] for ct in danh_sach_cau_thu)
            min_val = min(trong_so_danh_hieu[ct["danh_hieu"]] for ct in danh_sach_cau_thu)

            cau_thu_nhieu_danh_hieu = [ct for ct in danh_sach_cau_thu if trong_so_danh_hieu[ct["danh_hieu"]] == max_val]
            cau_thu_it_danh_hieu = [ct for ct in danh_sach_cau_thu if trong_so_danh_hieu[ct["danh_hieu"]] == min_val]

            print("\nCầu thủ có danh hiệu cao nhất:")
            for ct in cau_thu_nhieu_danh_hieu:
                print(f"- Mã CT: {ct['ma_ct']} | Tên: {ct['ten_ct']} | Danh hiệu: {ct['danh_hieu']}")
            print("Cầu thủ có danh hiệu thấp nhất:")
            for ct in cau_thu_it_danh_hieu:
                print(f"- Mã CT: {ct['ma_ct']} | Tên: {ct['ten_ct']} | Danh hiệu: {ct['danh_hieu']}")

        case 10:
            print("Thoát chương trình. Hẹn gặp lại!")
            break