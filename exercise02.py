""" 
Phân tích lỗi:
    - Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính chất Đa hình (Polymorphism) trong Python
    vì hệ thống không cần biết đối tượng cụ thể là Mage hay AssassinNó chỉ cần biết mọi đối tượng trong danh sách 
    đều có interface chung là phương thức use_ultimate()

    - Lỗi NotImplementedError chỉ phát sinh khi vòng lặp thực thi đến lượt đối tượng Assassin thực hiện chiêu cuối 
    trong giao tranh (khi hàm được gọi). -> game sẽ bị crash ngay giữa trận đấu, khiến người chơi mất kết nối hoặc hỏng ván đấu.

    - Khi đã  import và sử dụng module abc (Abstract Base Classes) kèm decorator @abstractmethod cho lớp Hero,
    nếu lớp Assassin vẫn ngoan cố không ghi đè hàm use_ultimate() -> Lỗi TypeError sẽ văng ra ngay tại thời điểm 
    khởi tạo (trong giai đoạn Loading trận đấu).

    - Nguyên lý Fail Fast (Thất bại nhanh/Báo lỗi sớm) được thể hiện qua việc hệ thống dừng lại ngay lập tức 
    khi phát hiện trạng thái sai lệch. -> bắt lỗi ngay trong quá trình phát triển
"""

# sửa code
from abc import ABC, abstractmethod

# Lớp cha: Khuôn mẫu Tướng sử dụng Abstract Base Class
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        # Không cần nội dung, @abstractmethod ép buộc lớp con phải ghi đè
        pass

# Lớp con 1: Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ (Đã sửa lỗi ghi đè)
class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN TRẬN ĐẤU ---
print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# Vòng lặp Đa hình
for hero in team_heroes:
    hero.use_ultimate()