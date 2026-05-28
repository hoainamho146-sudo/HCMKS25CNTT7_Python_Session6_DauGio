total_products = 0
total_box_quantity = 0

while True:
    box_quantity = int(input("Nhập số lượng của thùng:"))
    if (box_quantity < 0):
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif (box_quantity == 0):
        break
    else:
        total_products = total_products + 1
        total_box_quantity = total_box_quantity + total_products
        
print("Tổng số lượng sản phẩm thu được:", total_products)
print("Tổng số thùng hàng hợp lệ:", total_box_quantity)