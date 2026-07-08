# Hướng Dẫn Cấu Hình Trò Chơi

## 🎮 Các Cấu Hình Độ Khó

### 1. Dễ (Easy Mode)

**Đặc điểm**: Ít chướng ngại vật, nhiều mồi, chậm
**Phù hợp cho**: Người mới, kiểm tra logic

**Cách cấu hình** - Sửa trong hàm `reset_game()`:
```python
def reset_game(self):
    self.snake = [(COLS//2, ROWS//2)]
    self.foods = [self.spawn_food() for _ in range(5)]  # ← Nhiều mồi
    self.obstacles = self.spawn_obstacles(5)            # ← Ít chướng ngại vật
    self.score = 0
    self.path = []
    self.steps = 0
    self.game_over = False
```

**Sửa FPS** (ở đầu file):
```python
FPS = 8  # Chậm hơn, dễ theo dõi
```

**Kết quả**: Rắn có nhiều thời gian để tìm mồi

---

### 2. Trung Bình (Normal Mode) - MẶC ĐỊNH

**Đặc điểm**: Cân bằng giữa khó độ
**Phù hợp cho**: Hầu hết người dùng

**Cấu hình hiện tại**:
```python
def reset_game(self):
    self.snake = [(COLS//2, ROWS//2)]
    self.foods = [self.spawn_food() for _ in range(3)]  # 3 mồi
    self.obstacles = self.spawn_obstacles(12)           # 12 chướng ngại vật
    self.score = 0
    self.path = []
    self.steps = 0
    self.game_over = False

FPS = 15
```

---

### 3. Khó (Hard Mode)

**Đặc điểm**: Nhiều chướng ngại vật, ít mồi, nhanh
**Phù hợp cho**: Thách thức, tối ưu hóa AI

**Cách cấu hình**:
```python
def reset_game(self):
    self.snake = [(COLS//2, ROWS//2)]
    self.foods = [self.spawn_food() for _ in range(1)]  # ← 1 mồi
    self.obstacles = self.spawn_obstacles(20)           # ← Nhiều chướng ngại vật
    self.score = 0
    self.path = []
    self.steps = 0
    self.game_over = False

FPS = 20  # Nhanh, khó theo dõi
```

---

### 4. Siêu Khó (Insane Mode)

**Đặc điểm**: Tối đa độ khó
**Phù hợp cho**: Stress test, kiểm tra kỹ năng AI

**Cấu hình**:
```python
def reset_game(self):
    self.snake = [(COLS//2, ROWS//2)]
    self.foods = [self.spawn_food() for _ in range(1)]  # 1 mồi
    self.obstacles = self.spawn_obstacles(25)           # 25 chướng ngại vật!
    self.score = 0
    self.path = []
    self.steps = 0
    self.game_over = False

FPS = 25  # Cực kỳ nhanh
```

---

## 🎯 Cấu Hình Bản Đồ

### A. Bản Đồ Nhỏ (10x10)
```python
WIDTH = 200
HEIGHT = 200
GRID_SIZE = 20
COLS = 10
ROWS = 10
```

**Ưu điểm**: Nhanh, dễ tính toán
**Nhược điểm**: Ít không gian, dễ kẹt

---

### B. Bản Đồ Chuẩn (30x30) - MẶC ĐỊNH
```python
WIDTH = 600
HEIGHT = 600
GRID_SIZE = 20
COLS = 30
ROWS = 30
```

**Ưu điểm**: Cân bằng
**Nhược điểm**: Trung bình

---

### C. Bản Đồ Lớn (50x50)
```python
WIDTH = 1000
HEIGHT = 1000
GRID_SIZE = 20
COLS = 50
ROWS = 50
```

**Ưu điểm**: Nhiều không gian
**Nhược điểm**: Chậm, khó nhìn

---

## ⚙️ Tùy Chỉnh Chế Độ Chơi

### Mode 1: Tìm Mồi Gần Nhất (Mặc Định)
```python
def find_closest_food(self):
    """Tìm mồi gần nhất"""
    if not self.foods:
        return []
    
    closest_food = None
    closest_path = None
    min_distance = float('inf')
    
    for food in self.foods:
        path = self.a_star(self.snake[0], food)
        distance = len(path)
        if distance > 0 and distance < min_distance:
            min_distance = distance
            closest_food = food
            closest_path = path
    
    return closest_path if closest_path else []
```

---

### Mode 2: Tìm Mồi Xa Nhất (Khám Phá)
```python
def find_farthest_food(self):
    """Tìm mồi xa nhất"""
    if not self.foods:
        return []
    
    farthest_food = None
    farthest_path = None
    max_distance = 0
    
    for food in self.foods:
        path = self.a_star(self.snake[0], food)
        distance = len(path)
        if distance > max_distance:
            max_distance = distance
            farthest_food = food
            farthest_path = path
    
    return farthest_path if farthest_path else []
```

---

### Mode 3: Tìm Mồi Theo Ưu Tiên (Cao Cấp)
```python
def find_priority_food(self):
    """Tìm mồi theo ưu tiên"""
    if not self.foods:
        return []
    
    priority_scores = {}
    
    for food in self.foods:
        path = self.a_star(self.snake[0], food)
        distance = len(path)
        
        # Ưu tiên = Điểm/Khoảng cách
        score = 10 / max(distance, 1)
        priority_scores[food] = score
    
    best_food = max(priority_scores, key=priority_scores.get)
    return self.a_star(self.snake[0], best_food)
```

---

## 🎨 Tùy Chỉnh Màu Sắc

Sửa các hằng số màu ở đầu file:

```python
# Màu hiện tại
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)      # Đầu rắn
RED = (255, 0, 0)        # Mồi
GRAY = (100, 100, 100)   # Chướng ngại vật
YELLOW = (255, 255, 0)   # Đường dẫn
CYAN = (0, 255, 255)     # Thân rắn

# Có thể thay bằng:
DARK_GREEN = (34, 139, 34)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
```

---

## 📊 Cấu Hình Tốc Độ

### FPS (Khung Hình / Giây)

```python
FPS = 5      # Siêu chậm - Tối ưu hóa, dễ debug
FPS = 10     # Chậm - Dễ theo dõi
FPS = 15     # Thường - Cân bằng (mặc định)
FPS = 20     # Nhanh - Thử thách
FPS = 30     # Rất nhanh - Cực khó
```

**Ảnh hưởng**:
- FPS thấp → Tính toán A* có thời gian hơn
- FPS cao → Game sắc nét, khó nhìn

---

## 🚀 Tùy Chỉnh AI

### A. Tần Suất Tính Toán Đường Dẫn

Trong `update()`:
```python
# Mặc định: Tính lại mỗi 10 bước
if not self.path or self.steps % 10 == 0:
    self.path = self.find_closest_food()

# Thay đổi:
if not self.path or self.steps % 5 == 0:   # Thường xuyên hơn
if not self.path or self.steps % 20 == 0:  # Ít thường xuyên hơn
if not self.path:                           # Chỉ khi hết đường dẫn
```

---

### B. Tần Suất Di Chuyển Chướng Ngại Vật

Trong `move_obstacles()`:
```python
# Mặc định: 20% di chuyển
if random.random() < 0.2:  

# Thay đổi:
if random.random() < 0.1:   # Ít di chuyển (5% cơ hội)
if random.random() < 0.5:   # Thường di chuyển (50% cơ hội)
if random.random() < 1.0:   # Luôn di chuyển (100% cơ hội)
```

---

## 💾 Ví Dụ Hoàn Chỉnh

### Cấu Hình Dễ - "Learning Mode"
```python
# Ở đầu file
WIDTH = 600
HEIGHT = 600
GRID_SIZE = 20
FPS = 8

# Trong reset_game()
self.foods = [self.spawn_food() for _ in range(5)]
self.obstacles = self.spawn_obstacles(3)
```

### Cấu Hình Khó - "Challenge Mode"
```python
# Ở đầu file
WIDTH = 600
HEIGHT = 600
GRID_SIZE = 20
FPS = 20

# Trong reset_game()
self.foods = [self.spawn_food() for _ in range(1)]
self.obstacles = self.spawn_obstacles(25)

# Trong move_obstacles()
if random.random() < 0.5:  # Nhiều chuyển động
```

---

## 🧪 Test & Debug

### Chế Độ Debug
Thêm vào đầu file:
```python
DEBUG = True

def debug_print(msg):
    if DEBUG:
        print(msg)
```

Sử dụng:
```python
def move_snake(self):
    if not self.path:
        self.path = self.find_closest_food()
        debug_print(f"Path calculated: {self.path}")
    
    if self.path:
        next_pos = self.path.pop(0)
        debug_print(f"Moving to: {next_pos}")
```

---

## 📈 Đo Lường Hiệu Suất

### Thêm Thống Kê
```python
def __init__(self):
    # ...
    self.stats = {
        'foods_eaten': 0,
        'path_calculations': 0,
        'avg_path_length': 0,
        'collisions': 0
    }

def find_closest_food(self):
    self.stats['path_calculations'] += 1
    # ...

def move_snake(self):
    # ...
    if next_pos in self.foods:
        self.stats['foods_eaten'] += 1
```

---

**Hãy thử các cấu hình khác nhau để tìm mức độ khó mà bạn thích!**
