soLuongHoaDon = int(input("Nhập số lượng hóa đơn trong ca: "))

# Nhập hóa đơn đầu tiên để khởi tạo
giaTri = int(input("Nhập giá trị hóa đơn thứ 1: "))
tongDoanhThu = giaTri
hoaDonLonNhat = giaTri
hoaDonNhoNhat = giaTri

for i in range(2, soLuongHoaDon + 1):
    giaTri = int(input("Nhập giá trị hóa đơn thứ %d: " % i))
    tongDoanhThu += giaTri
    if giaTri > hoaDonLonNhat:
        hoaDonLonNhat = giaTri
    if giaTri < hoaDonNhoNhat:
        hoaDonNhoNhat = giaTri

print("\n--- BÁO CÁO DOANH THU CA RIKKEI STORE ---\n")
print("Tổng doanh thu: %d VND" % tongDoanhThu)
print("Hóa đơn có giá trị cao nhất: %d VND" % hoaDonLonNhat)
print("Hóa đơn có giá trị thấp nhất: %d VND" % hoaDonNhoNhat)
