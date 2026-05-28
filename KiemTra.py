print("CÂU 1:")

quantity = int(input("Nhập số lượng tồn kho: "))

if quantity >= 50:
    print("Tình trạng: Hàng đầy kho")
elif 10 <= quantity < 50:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

print()

print("CÂU 2: THỐNG KÊ HÀNG LỖI THU HỒI")

total_defective = 0

while True:
    defective_quantity = int(input("Nhập số lượng hàng lỗi của quầy (nhập -1 để kết thúc): "))

    if defective_quantity == -1:
        break

    total_defective += defective_quantity

print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_defective}")

print()
print("CÂU 3")

print("Mặt hàng: Bàn phím cơ")

stock = 100
print(f"Tồn kho hiện tại: {stock}")

while True:
    export_quantity = int(input("Nhập số lượng muốn xuất: "))

    if export_quantity < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif export_quantity > stock:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        stock -= export_quantity
        print("=> Xuất kho thành công!")
        print(f"Tồn kho còn lại: {stock}")
        break