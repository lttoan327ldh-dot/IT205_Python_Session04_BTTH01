order = float(input('Nhập tổng tiền hóa đơn ban đầu: '))
discount = 0


print(' --- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---')
if order >= 500000 :
    discount = order * 0.1
print(f' Số tiền được giảm giá: {discount} VND')
print(f' Tổng tiền khách phải trả: {order - discount} VND')

