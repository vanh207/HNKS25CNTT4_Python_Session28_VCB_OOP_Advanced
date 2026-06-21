class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        self.total_revenue = revenue if revenue > 0 else 0

    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"

    def update(self, price=None, quantity_sold=None, discount=None):
        if price is not None:
            self.price = price
        if quantity_sold is not None:
            self.quantity_sold = quantity_sold
        if discount is not None:
            self.discount = discount
        self.calculate_revenue()
        self.classify_revenue()


class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, id, name, price, quantity_sold, discount):
        for p in self.products:
            if p.id == id:
                return False, "Mã sản phẩm đã tồn tại!"
        
        product = Product(id, name, price, quantity_sold, discount)
        self.products.append(product)
        return True, "Thêm sản phẩm thành công!"

    def find_product(self, id):
        for p in self.products:
            if p.id == id:
                return p
        return None

    def show_all(self):
        if len(self.products) == 0:
            return "Danh sách sản phẩm đang rỗng!"
        
        result = "\n" + "=" * 110 + "\n"
        result += f"{'Mã SP':<10} {'Tên sản phẩm':<25} {'Giá bán':<15} {'Số lượng':<10} {'Giảm giá':<15} {'Doanh thu':<15} {'Loại':<10}\n"
        result += "-" * 110 + "\n"
        
        for p in self.products:
            result += f"{p.id:<10} {p.name:<25} {p.price:<15,} {p.quantity_sold:<10} {p.discount:<15,} {p.total_revenue:<15,} {p.revenue_type:<10}\n"
        
        result += "=" * 110
        return result

    def update_product(self, id, price, quantity_sold, discount):
        product = self.find_product(id)
        if product is None:
            return False, "Không tìm thấy sản phẩm cần cập nhật!"
        
        product.update(price, quantity_sold, discount)
        return True, "Cập nhật sản phẩm thành công!"

    def delete_product(self, id):
        product = self.find_product(id)
        if product is None:
            return False, "Không tìm thấy sản phẩm cần xóa!"
        
        self.products.remove(product)
        return True, "Xóa sản phẩm thành công!"

    def search_product(self, keyword):
        keyword = keyword.lower().strip()
        results = []
        for p in self.products:
            if keyword in p.name.lower():
                results.append(p)
        return results

    def statistics(self):
        if len(self.products) == 0:
            return "Chưa có dữ liệu để thống kê!"
        
        stats = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}
        for p in self.products:
            stats[p.revenue_type] += 1
        
        result = "\n" + "-" * 40 + "\n"
        result += f"{'Phân loại doanh thu':<25} {'Số lượng sản phẩm':<15}\n"
        result += "-" * 40 + "\n"
        for type_name, count in stats.items():
            result += f"{type_name:<25} {count:<15}\n"
        result += "-" * 40
        return result


def input_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Giá trị phải lớn hơn hoặc bằng 0!")
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def input_integer_range(prompt, min_val, max_val):
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"Giá trị phải nằm trong khoảng từ {min_val} đến {max_val}!")
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")


def input_non_empty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Giá trị không được để trống!")


def display_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thống kê doanh thu")
    print("7. Thoát")
    print("=====================================")


def main():
    manager = ProductManager()
    
    sample_products = [
        ("SP001", "Laptop Dell", 15000000, 3, 2000000),
        ("SP002", "Chuột Logitech", 350000, 20, 500000),
        ("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000),
        ("SP004", "Màn hình Samsung", 4500000, 5, 0),
        ("SP005", "Tai nghe Sony", 2500000, 1, 0)
    ]
    
    for id, name, price, qty, discount in sample_products:
        manager.add_product(id, name, price, qty, discount)
    
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == "1":
            print(manager.show_all())
        
        elif choice == "2":
            print("\n--- THÊM SẢN PHẨM MỚI ---")
            id = input_non_empty_string("Nhập mã sản phẩm: ").upper()
            name = input_non_empty_string("Nhập tên sản phẩm: ")
            price = input_positive_number("Nhập giá bán: ")
            quantity_sold = input_integer_range("Nhập số lượng đã bán (0-10000): ", 0, 10000)
            discount = input_positive_number("Nhập giảm giá: ")
            
            success, message = manager.add_product(id, name, price, quantity_sold, discount)
            print(message)
        
        elif choice == "3":
            print("\n--- CẬP NHẬT SẢN PHẨM ---")
            id = input_non_empty_string("Nhập mã sản phẩm cần cập nhật: ").upper()
            
            product = manager.find_product(id)
            if product is None:
                print("Không tìm thấy sản phẩm cần cập nhật!")
                continue
            
            print(f"Đang cập nhật sản phẩm: {product.name}")
            price = input_positive_number(f"Nhập giá bán mới ({product.price}): ") or product.price
            quantity_sold = input_integer_range(f"Nhập số lượng đã bán mới ({product.quantity_sold}): ", 0, 10000) or product.quantity_sold
            discount = input_positive_number(f"Nhập giảm giá mới ({product.discount}): ") or product.discount
            
            success, message = manager.update_product(id, price, quantity_sold, discount)
            print(message)
        
        elif choice == "4":
            print("\n--- XÓA SẢN PHẨM ---")
            id = input_non_empty_string("Nhập mã sản phẩm cần xóa: ").upper()
            
            product = manager.find_product(id)
            if product is None:
                print("Không tìm thấy sản phẩm cần xóa!")
                continue
            
            print(f"Bạn có chắc muốn xóa sản phẩm '{product.name}' không? (Y/N): ")
            confirm = input().strip().lower()
            
            if confirm == "y":
                success, message = manager.delete_product(id)
                print(message)
            elif confirm == "n":
                print("Đã hủy thao tác xóa!")
            else:
                print("Lựa chọn không hợp lệ!")
        
        elif choice == "5":
            print("\n--- TÌM KIẾM SẢN PHẨM ---")
            keyword = input("Nhập từ khóa tìm kiếm: ").strip()
            
            if not keyword:
                print("Từ khóa không được để trống!")
                continue
            
            results = manager.search_product(keyword)
            if len(results) == 0:
                print("Không tìm thấy sản phẩm phù hợp!")
            else:
                print(f"\nTìm thấy {len(results)} sản phẩm:")
                print("-" * 80)
                for p in results:
                    print(f"{p.id:<10} {p.name:<30} {p.price:<15,} {p.quantity_sold:<10} {p.total_revenue:<15,}")
                print("-" * 80)
        
        elif choice == "6":
            print(manager.statistics())
        
        elif choice == "7":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-7!")
if __name__ == "__main__":
    main()