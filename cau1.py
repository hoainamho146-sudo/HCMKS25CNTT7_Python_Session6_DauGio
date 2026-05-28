price = int(input("Nhập đơn giá:"))
quantity = int(input("Nhập số lượng mua:"))

total = price * quantity
discount = 0
if (total >= 1000000):
    discount = total * 0.1
    print("Đơn được giảm", discount)
else:
    print("Không giảm giá")

print("Số tiền phải thanh toán:", total - discount)