# Trò Chơi Rắn Săn Mồi với A* Pathfinding - Bài Tập Lớn TTNT

## Mô Tả
Đây là một trò chơi rắn thông minh sử dụng thuật toán A* (A-Star) để điều khiển rắn tự động tìm đường đến mục tiêu, tránh chướng ngại vật.

## Các Yêu Cầu Đã Hoàn Thành

### ✅ Yêu Cầu Chính:
1. **Xây dựng trò chơi rắn trên bản đồ lưới (Grid-based)**
   - Bản đồ 30x30 ô với kích thước mỗi ô là 20x20 pixel
   - Hiển thị lưới để dễ theo dõi vị trí

2. **Rắn ăn mồi** 
   - Rắn tự động tìm và ăn mồi
   - Hỗ trợ nhiều mục tiêu (3 mồi tại một thời điểm)
   - Mỗi khi ăn mồi, điểm số tăng thêm 10
   - Mồi được sinh ra ngẫu nhiên tại vị trí mới

3. **Chuyển động của rắn**
   - Rắn di chuyển từng bước theo đường dẫn
   - Duy trì thân rắn đúng cách (thêm đầu, xóa đuôi khi di chuyển)

### ✅ Yêu Cầu Nâng Cao:
4. **Thuật Toán A* (A-Star Pathfinding)**
   - Tìm đường tối ưu từ vị trí rắn đến mồi
   - Tính toán chi phí và heuristic sử dụng Manhattan Distance
   - Tránh chướng ngại vật trong khi tìm đường

5. **Cập Nhật Đường Đi Động Tính**
   - Khi chướng ngại vật di chuyển → Tính toán lại đường dẫn
   - Khi mồi thay đổi vị trí → Cập nhật mục tiêu mới
   - Tự động tìm mồi gần nhất trong số nhiều mục tiêu

6. **Hỗ Trợ Nhiều Cấu Hình & Chướng Ngại Vật**
   - **Nhiều mồi**: 3 mục tiêu cùng lúc (có thể mở rộng)
   - **Chướng ngại vật di động**: 12 chướng ngại vật di chuyển ngẫu nhiên
   - **Kiểu chướng ngại vật khác nhau**: Có thể dễ dàng thêm các kiểu khác nhau
   - **Độ phức tạp có thể cấu hình**: Thay đổi số lượng mồi, chướng ngại vật

## Tính Năng Chính

### Hiệu Ứng Hình Ảnh
- 🟢 **Đầu rắn**: Xanh lá cây với mắt (chấm trắng)
- 🔵 **Thân rắn**: Xanh nước biển
- 🔴 **Mồi**: Đỏ
- ⬜ **Chướng ngại vật**: Xám
- 🟡 **Đường dẫn**: Vàng (hiển thị 5 bước tiếp theo)

### Giao Diện
- Hiển thị **Điểm số** (Score)
- Hiển thị **Số bước** (Steps)
- Hiển thị **Độ dài rắn** (Length)
- Thông báo khi Game Over

## Cấu Trúc Code

### Các Phương Thức Chính

#### `a_star(start, goal)`
Thuật toán A* tiêu chuẩn:
- **Input**: Điểm khởi đầu, điểm đích
- **Output**: Danh sách tọa độ từ khởi đầu đến đích
- **Heuristic**: Manhattan Distance
- **Tránh**: Chướng ngại vật + thân rắn (ngoại trừ đuôi)

#### `find_closest_food()`
- Tìm mồi gần nhất trong tất cả mồi
- Sử dụng A* để tính khoảng cách đến mỗi mồi
- Trả về đường dẫn tới mồi gần nhất

#### `move_snake()`
- Di chuyển rắn theo đường dẫn A*
- Kiểm tra va chạm
- Xử lý ăn mồi

#### `move_obstacles()`
- Di chuyển chướng ngại vật ngẫu nhiên
- Tránh xung đột với rắn, mồi

#### `draw()`
- Vẽ bản đồ, rắn, mồi, chướng ngại vật
- Vẽ đường dẫn A* (trực quan hóa)
- Hiển thị UI thông tin

## Cách Sử Dụng

### Cài Đặt Thư Viện
```bash
pip install pygame
```

### Chạy Game
```bash
python snake.py
```

### Phím Điều Khiển
- **R**: Khởi động lại game (sau khi Game Over)
- **ESC**: Thoát game

## Thông Số Cấu Hình

Có thể điều chỉnh trong file:

```python
WIDTH = 600              # Chiều rộng cửa sổ
HEIGHT = 600             # Chiều cao cửa sổ
GRID_SIZE = 20           # Kích thước mỗi ô lưới
FPS = 15                 # Tốc độ trò chơi (khung hình/giây)
```

Trong hàm `reset_game()`:
```python
self.foods = [self.spawn_food() for _ in range(3)]    # Số lượng mồi
self.obstacles = self.spawn_obstacles(12)              # Số lượng chướng ngại vật
```

## Giải Thích Thuật Toán A*

### Cách Hoạt Động
1. **Open Set**: Tập hợp các nút cần khám phá
2. **Closed Set**: Tập hợp các nút đã khám phá
3. **g_score**: Chi phí từ điểm khởi đầu đến nút hiện tại
4. **f_score**: g_score + heuristic (Manhattan Distance)

### Công Thức
- **Manhattan Distance**: |x1 - x2| + |y1 - y2|
- **f(n) = g(n) + h(n)**
  - g(n): Chi phí thực tế từ start đến n
  - h(n): Heuristic từ n đến goal

## Kết Quả Mong Đợi

Game sẽ:
- ✅ Tự động điều khiển rắn để ăn mồi
- ✅ Tránh các chướng ngại vật
- ✅ Ưu tiên mồi gần nhất
- ✅ Cập nhật đường đi khi chướng ngại vật di chuyển
- ✅ Kết thúc khi rắn va chạm với chướng ngại vật

## Độ Khó Có Thể Tùy Chỉnh

### Dễ
```python
self.foods = [self.spawn_food() for _ in range(5)]
self.obstacles = self.spawn_obstacles(5)
FPS = 10
```

### Trung Bình (Mặc Định)
```python
self.foods = [self.spawn_food() for _ in range(3)]
self.obstacles = self.spawn_obstacles(12)
FPS = 15
```

### Khó
```python
self.foods = [self.spawn_food() for _ in range(1)]
self.obstacles = self.spawn_obstacles(20)
FPS = 20
```

## Các Tính Năng Có Thể Mở Rộng

1. **Thêm các kiểu chướng ngại vật**: Static/Dynamic/Rotating
2. **Hỗ trợ nhiều loại mồi**: Với điểm số khác nhau
3. **Bản đồ tùy chỉnh**: Tải từ file
4. **Chế độ nhiều người chơi**: Rắn với AI khác
5. **Thống kê chi tiết**: Lưu kết quả game

## Công Nghệ Sử Dụng

- **Python 3.7+**
- **Pygame**: Thư viện đồ họa 2D
- **Heapq**: Cấu trúc dữ liệu Priority Queue
- **A* Algorithm**: Thuật toán tìm đường tối ưu

---

**Bài tập được hoàn thành với tất cả các yêu cầu bắt buộc và nâng cao.**
