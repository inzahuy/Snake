# 🚀 Quick Start Guide - Hướng Dẫn Nhanh

## ⚡ Bắt Đầu Ngay (5 phút)

### 1️⃣ Cài Đặt (1 phút)
```bash
pip install pygame
```

### 2️⃣ Chạy Game (1 phút)
```bash
python snake.py
```

### 3️⃣ Xem Game Chạy (3 phút)
- 🟢 Rắn xanh tự động ăn mồi 🔴
- ⬜ Tránh chướng ngại vật xám
- 🟡 Đường vàng cho thấy 5 bước tiếp theo
- 📊 Theo dõi điểm, số bước, độ dài rắn

---

## 🎮 Điều Khiển

| Phím | Chức Năng |
|------|----------|
| **R** | Khởi động lại game (sau Game Over) |
| **ESC** | Thoát game |

---

## 📊 Game Over Khi

- ❌ Rắn va chạm với chướng ngại vật
- ❌ Rắn va chạm với chính nó

---

## 🎯 Mục Tiêu

✅ Rắn ăn được nhiều mồi nhất
✅ Tránh chướng ngại vật
✅ Đạt điểm số cao nhất

---

## 🎨 Ghi Chú

- 🟢 **Đầu rắn**: Phía trước (có mắt)
- 🔵 **Thân rắn**: Phía sau
- 🔴 **Mồi**: Mục tiêu cần ăn
- ⬜ **Chướng ngại vật**: Cần tránh
- 🟡 **Đường dẫn**: A* tính toán

---

## 🧠 Thuật Toán Đằng Sau

Rắn sử dụng **A* Pathfinding** - một thuật toán thông minh để:
1. Tìm mồi gần nhất
2. Tính đường tối ưu
3. Tránh chướng ngại vật
4. Cập nhật lại khi thế giới thay đổi

**Kết quả**: Rắn luôn làm việc thông minh nhất có thể!

---

## 💡 Mẹo

### Để Chơi Dễ Hơn
Sửa trong `reset_game()`:
```python
self.obstacles = self.spawn_obstacles(3)  # Ít chướng ngại vật hơn
```

### Để Chơi Khó Hơn
```python
self.obstacles = self.spawn_obstacles(25)  # Nhiều chướng ngại vật
FPS = 25  # Game nhanh hơn
```

### Để Thêm Nhiều Mồi
```python
self.foods = [self.spawn_food() for _ in range(10)]  # 10 mồi
```

---

## 📖 Tài Liệu Chi Tiết

| File | Nội Dung |
|------|----------|
| **README.md** | Hướng dẫn tổng quát |
| **A_STAR_ALGORITHM.md** | Thuật toán chi tiết |
| **CONFIGURATION_GUIDE.md** | Cách cấu hình |
| **COMPLETION_SUMMARY.md** | Tóm tắt hoàn thành |

---

## ❓ Vấn Đề Thường Gặp

### ❌ "ModuleNotFoundError: No module named 'pygame'"
**Giải pháp**: Cài pygame
```bash
pip install pygame
```

### ❌ Game chạy rất chậm
**Giải pháp**: Tăng FPS trong file snake.py
```python
FPS = 20  # Tăng từ 15
```

### ❌ Rắn luôn va chạm
**Giải pháp**: Giảm số chướng ngại vật
```python
self.obstacles = self.spawn_obstacles(5)  # Từ 12 xuống 5
```

---

## 🎓 Học Tập

**Đây không chỉ là trò chơi, đây là bài học**:

1. **Lập Trình Hướng Đối Tượng** - Cấu trúc class SnakeGame
2. **Thuật Toán A*** - Pathfinding thông minh
3. **Pygame** - Lập trình đồ họa 2D
4. **Game Development** - Vòng lặp game chính
5. **Python** - Các tính năng nâng cao

---

## 📈 Tiếp Theo

Sau khi hiểu code này, bạn có thể:
- ✅ Thêm nhiều loại mồi
- ✅ Tạo chế độ multiplayer
- ✅ Dùng thuật toán A* cho các ứng dụng khác
- ✅ Tạo các trò chơi AI khác

---

**Vậy, hãy bắt đầu chơi ngay!** 🎮
```bash
python snake.py
```

**Chúc bạn chơi vui! 🎉**
