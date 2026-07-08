import pygame
import random
import heapq
import sys
from collections import deque

WIDTH = 600
HEIGHT = 600
GRID_SIZE = 20
COLS = int(WIDTH / GRID_SIZE)
ROWS = int(HEIGHT / GRID_SIZE)
FPS = 15

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GRAY = (100, 100, 100)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)

# Cấu hình cấp độ khó độ
DIFFICULTY_LEVELS = {
    'EASY': {'foods': 5, 'obstacles': 3, 'fps': 8, 'color': (34, 139, 34)},
    'NORMAL': {'foods': 3, 'obstacles': 12, 'fps': 15, 'color': YELLOW},
    'HARD': {'foods': 1, 'obstacles': 25, 'fps': 20, 'color': RED}
}

# Hướng di chuyển
DIRECTIONS = {
    'UP': (0, -1),
    'DOWN': (0, 1),
    'LEFT': (-1, 0),
    'RIGHT': (1, 0)
}

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Rắn Săn Mồi A*')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 60)
        self.difficulty = 'NORMAL'
        self.mode = 'AI'  # 'AI' hoặc 'MANUAL'
        self.manual_direction = 'RIGHT'  # Hướng hiện tại khi chơi thủ công
        
        # Show menu cho đến khi người dùng chọn đủ
        while True:
            self.show_mode_menu()
            if self.show_difficulty_menu():
                break
        
        self.reset_game()

    def show_mode_menu(self):
        """Hiển thị menu chọn chế độ chơi (AI hoặc Manual) - Chọn bằng chuột"""
        selecting = True
        selected_mode = 'AI'
        
        # Tạo hộp cho mỗi chế độ
        mode_boxes = {
            'AI': pygame.Rect(100, 200, 400, 80),
            'MANUAL': pygame.Rect(100, 320, 400, 80)
        }
        
        while selecting:
            self.screen.fill(BLACK)
            
            # Tiêu đề
            title = self.large_font.render('CHON CHE DO CHOI', True, WHITE)
            title_rect = title.get_rect(center=(WIDTH//2, 80))
            self.screen.blit(title, title_rect)
            
            # Các lựa chọn
            modes = ['AI', 'MANUAL']
            mode_descriptions = {
                'AI': 'Ran tu dong tim duong (A* Algorithm)',
                'MANUAL': 'Ban dieu khien (Phim mui ten)'
            }
            
            for mode in modes:
                box = mode_boxes[mode]
                color = DIFFICULTY_LEVELS['NORMAL']['color'] if mode == selected_mode else GRAY
                
                # Vẽ hộp chọn
                pygame.draw.rect(self.screen, color, box, 3 if mode == selected_mode else 1)
                
                # Vẽ text
                text = self.font.render(mode, True, color)
                desc = pygame.font.Font(None, 20).render(mode_descriptions[mode], True, WHITE)
                
                text_rect = text.get_rect(center=(box.centerx, box.centery - 15))
                desc_rect = desc.get_rect(center=(box.centerx, box.centery + 15))
                
                self.screen.blit(text, text_rect)
                self.screen.blit(desc, desc_rect)
            
            # Hướng dẫn
            hint = pygame.font.Font(None, 24).render('Click hoac UP/DOWN: Chon | ENTER: Xac nhan', True, WHITE)
            hint_rect = hint.get_rect(center=(WIDTH//2, HEIGHT-50))
            self.screen.blit(hint, hint_rect)
            
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    for mode, box in mode_boxes.items():
                        if box.collidepoint(mouse_pos):
                            selected_mode = mode
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        selected_mode = 'MANUAL' if selected_mode == 'AI' else 'AI'
                    elif event.key == pygame.K_DOWN:
                        selected_mode = 'AI' if selected_mode == 'MANUAL' else 'MANUAL'
                    elif event.key == pygame.K_RETURN:
                        self.mode = selected_mode
                        selecting = False
            
            self.clock.tick(10)

    def show_difficulty_menu(self):
        """Hiển thị menu chọn cấp độ khó độ - Có nút quay lại"""
        selecting = True
        selected_difficulty = 'NORMAL'
        
        # Tạo hộp cho mỗi cấp độ
        difficulty_boxes = {
            'EASY': pygame.Rect(100, 150, 400, 60),
            'NORMAL': pygame.Rect(100, 230, 400, 60),
            'HARD': pygame.Rect(100, 310, 400, 60)
        }
        back_box = pygame.Rect(100, 420, 400, 50)
        
        while selecting:
            self.screen.fill(BLACK)
            
            # Tiêu đề
            title = self.large_font.render('CHON CAP DO', True, WHITE)
            title_rect = title.get_rect(center=(WIDTH//2, 50))
            self.screen.blit(title, title_rect)
            
            # Vẽ các lựa chọn cấp độ
            difficulties = ['EASY', 'NORMAL', 'HARD']
            
            for diff in difficulties:
                box = difficulty_boxes[diff]
                color = DIFFICULTY_LEVELS[diff]['color'] if diff == selected_difficulty else GRAY
                
                # Vẽ hộp
                pygame.draw.rect(self.screen, color, box, 3 if diff == selected_difficulty else 1)
                
                # Vẽ text
                text = self.font.render(diff, True, color)
                text_rect = text.get_rect(center=(box.centerx, box.centery))
                self.screen.blit(text, text_rect)
            
            # Vẽ nút Back
            pygame.draw.rect(self.screen, WHITE, back_box, 1)
            back_text = self.font.render('BACK', True, WHITE)
            back_text_rect = back_text.get_rect(center=(back_box.centerx, back_box.centery))
            self.screen.blit(back_text, back_text_rect)
            
            # Hướng dẫn
            hint = pygame.font.Font(None, 24).render('Click hoac UP/DOWN: Chon | ENTER: Xac nhan | B: Quay lai', True, WHITE)
            hint_rect = hint.get_rect(center=(WIDTH//2, HEIGHT-30))
            self.screen.blit(hint, hint_rect)
            
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    for diff, box in difficulty_boxes.items():
                        if box.collidepoint(mouse_pos):
                            selected_difficulty = diff
                    if back_box.collidepoint(mouse_pos):
                        return False  # Quay lại show_mode_menu
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        idx = difficulties.index(selected_difficulty)
                        selected_difficulty = difficulties[(idx - 1) % len(difficulties)]
                    elif event.key == pygame.K_DOWN:
                        idx = difficulties.index(selected_difficulty)
                        selected_difficulty = difficulties[(idx + 1) % len(difficulties)]
                    elif event.key == pygame.K_RETURN:
                        self.difficulty = selected_difficulty
                        selecting = False
                    elif event.key == pygame.K_b:
                        return False  # Quay lại show_mode_menu
            
            self.clock.tick(10)
        
        return True

    def reset_game(self):
        """Đặt lại trạng thái game theo cấp độ đã chọn"""
        difficulty_config = DIFFICULTY_LEVELS[self.difficulty]
        
        self.snake = [(COLS//2, ROWS//2)]
        self.foods = [self.spawn_food() for _ in range(difficulty_config['foods'])]
        self.obstacles = self.spawn_obstacles(difficulty_config['obstacles'])
        self.score = 0
        self.path = []
        self.steps = 0
        self.game_over = False
        self.current_fps = difficulty_config['fps']

    def spawn_food(self):
        """Spawn a food item at a random empty position"""
        while True:
            pos = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
            foods = getattr(self, 'foods', [])
            obstacles = getattr(self, 'obstacles', [])
            if (pos not in self.snake and 
                pos not in foods and
                pos not in obstacles):
                return pos

    def spawn_obstacles(self, count):
        """Spawn multiple obstacles at random positions"""
        obs = []
        while len(obs) < count:
            pos = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
            if (pos not in self.snake and 
                pos not in self.foods and
                pos not in obs):
                obs.append(pos)
        return obs

    def move_obstacles(self):
        """Move obstacles randomly"""
        new_obs = []
        for ob in self.obstacles:
            if random.random() < 0.2: 
                moves = [(0,1), (0,-1), (1,0), (-1,0)]
                random.shuffle(moves)
                moved = False
                for dx, dy in moves:
                    nx, ny = ob[0] + dx, ob[1] + dy
                    if 0 <= nx < COLS and 0 <= ny < ROWS:
                        if ((nx, ny) not in self.snake and 
                            (nx, ny) not in self.foods and 
                            (nx, ny) not in new_obs and 
                            (nx, ny) not in self.obstacles):
                            new_obs.append((nx, ny))
                            moved = True
                            break
                if not moved:
                    new_obs.append(ob)
            else:
                new_obs.append(ob)
        self.obstacles = new_obs

    def heuristic(self, a, b):
        """Manhattan distance heuristic for A* algorithm"""
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def a_star(self, start, goal):
        """A* pathfinding algorithm to find path from start to goal"""
        avoid = set(self.obstacles + self.snake[:-1])

        open_set = []
        heapq.heappush(open_set, (0, start))
        came_from = {}
        g_score = {start: 0}
        f_score = {start: self.heuristic(start, goal)}
        closed_set = set()

        while open_set:
            _, current = heapq.heappop(open_set)
            
            if current in closed_set:
                continue
            closed_set.add(current)

            if current == goal:
                # Reconstruct path
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                return path[::-1]

            # Check all 4 adjacent cells
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = current[0] + dx, current[1] + dy
                neighbor = (nx, ny)
                
                # Check if neighbor is valid
                if not (0 <= nx < COLS and 0 <= ny < ROWS):
                    continue
                if neighbor in avoid or neighbor in closed_set:
                    continue

                tentative_g = g_score[current] + 1

                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + self.heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))

        return []  # No path found

    def find_closest_food(self):
        """Find the closest food using A* algorithm"""
        if not self.foods:
            return []
        
        # Find the closest food among all available foods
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

    def move_snake(self):
        """Move snake - AI mode (A*) or Manual mode (user control)"""
        if self.mode == 'AI':
            self.move_snake_ai()
        else:
            self.move_snake_manual()

    def move_snake_ai(self):
        """Move snake following the A* path (AI mode)"""
        if not self.path:
            self.path = self.find_closest_food()
        
        if self.path:
            next_pos = self.path.pop(0)
            head_x, head_y = next_pos
            
            # Check collision with obstacles or itself
            if (next_pos in self.obstacles or 
                next_pos in self.snake):
                self.game_over = True
                return
            
            # Add new head
            self.snake.insert(0, next_pos)
            
            # Check if food is eaten
            if next_pos in self.foods:
                self.foods.remove(next_pos)
                self.foods.append(self.spawn_food())
                self.score += 10
                self.path = []  # Recalculate path to new food
            else:
                # Remove tail if no food eaten
                self.snake.pop()
        else:
            # No path found - game over
            self.game_over = True

    def move_snake_manual(self):
        """Move snake according to user input (Manual mode)"""
        # Get next position based on manual direction
        dx, dy = DIRECTIONS[self.manual_direction]
        head_x, head_y = self.snake[0]
        next_pos = (head_x + dx, head_y + dy)
        
        # Check bounds
        if not (0 <= next_pos[0] < COLS and 0 <= next_pos[1] < ROWS):
            self.game_over = True
            return
        
        # Check collision with obstacles or itself
        if (next_pos in self.obstacles or 
            next_pos in self.snake):
            self.game_over = True
            return
        
        # Add new head
        self.snake.insert(0, next_pos)
        
        # Check if food is eaten
        if next_pos in self.foods:
            self.foods.remove(next_pos)
            self.foods.append(self.spawn_food())
            self.score += 10
        else:
            # Remove tail if no food eaten
            self.snake.pop()

    def draw(self):
        """Draw the game board"""
        self.screen.fill(BLACK)
        
        # Draw grid
        for x in range(0, WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, GRAY, (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, GRAY, (0, y), (WIDTH, y))
        
        # Draw snake
        for i, segment in enumerate(self.snake):
            x, y = segment[0] * GRID_SIZE, segment[1] * GRID_SIZE
            if i == 0:  # Head
                pygame.draw.rect(self.screen, GREEN, (x+1, y+1, GRID_SIZE-2, GRID_SIZE-2))
                pygame.draw.circle(self.screen, WHITE, (x + GRID_SIZE//2, y + GRID_SIZE//2), 3)
            else:  # Body
                pygame.draw.rect(self.screen, CYAN, (x+1, y+1, GRID_SIZE-2, GRID_SIZE-2))
        
        # Draw food
        for food in self.foods:
            x, y = food[0] * GRID_SIZE, food[1] * GRID_SIZE
            pygame.draw.rect(self.screen, RED, (x+3, y+3, GRID_SIZE-6, GRID_SIZE-6))
        
        # Draw obstacles
        for obs in self.obstacles:
            x, y = obs[0] * GRID_SIZE, obs[1] * GRID_SIZE
            pygame.draw.rect(self.screen, GRAY, (x+1, y+1, GRID_SIZE-2, GRID_SIZE-2))
        
        # Draw path (for visualization)
        for pos in self.path[:5]:  # Show first 5 steps
            x, y = pos[0] * GRID_SIZE, pos[1] * GRID_SIZE
            pygame.draw.circle(self.screen, YELLOW, (x + GRID_SIZE//2, y + GRID_SIZE//2), 2)
        
        # Draw UI
        score_text = self.font.render(f'Score: {self.score}', True, WHITE)
        steps_text = self.font.render(f'Steps: {self.steps}', True, WHITE)
        snake_len_text = self.font.render(f'Length: {len(self.snake)}', True, WHITE)
        difficulty_text = self.font.render(f'Difficulty: {self.difficulty}', True, DIFFICULTY_LEVELS[self.difficulty]['color'])
        mode_color = CYAN if self.mode == 'MANUAL' else GREEN
        mode_text = self.font.render(f'Mode: {self.mode}', True, mode_color)
        
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(steps_text, (10, 50))
        self.screen.blit(snake_len_text, (10, 90))
        self.screen.blit(difficulty_text, (WIDTH - 250, 10))
        self.screen.blit(mode_text, (WIDTH - 250, 50))
        
        # Show controls for manual mode
        if self.mode == 'MANUAL':
            controls = pygame.font.Font(None, 20).render('Arrow Keys: Move | R: Restart | N: New setup | ESC: Quit', True, CYAN)
            self.screen.blit(controls, (10, HEIGHT - 30))
        else:
            controls = pygame.font.Font(None, 20).render('R: Restart | N: New setup | ESC: Quit', True, GREEN)
            self.screen.blit(controls, (10, HEIGHT - 30))
        
        if self.game_over:
            game_over_text = self.font.render('GAME OVER!', True, RED)
            restart_text = pygame.font.Font(None, 28).render('R: Choi van moi | N: Chon che do/cap do | ESC: Thoat', True, YELLOW)
            
            game_over_rect = game_over_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 40))
            restart_rect = restart_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 20))
            
            pygame.draw.rect(self.screen, BLACK, game_over_rect.inflate(20, 20))
            pygame.draw.rect(self.screen, BLACK, restart_rect.inflate(20, 20))
            
            self.screen.blit(game_over_text, game_over_rect)
            self.screen.blit(restart_text, restart_rect)
        
        pygame.display.flip()

    def update(self):
        """Update game state"""
        if not self.game_over:
            self.move_obstacles()
            
            # Only calculate path for AI mode
            if self.mode == 'AI':
                if not self.path or self.steps % 10 == 0:
                    self.path = self.find_closest_food()
            
            self.move_snake()
            self.steps += 1

    def handle_input(self):
        """Handle user input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                key = event.key
                key_name = (event.unicode or '').lower()

                if key in (pygame.K_r, pygame.K_R) or key_name == 'r':
                    # Chơi ván mới với cùng chế độ và cấp độ
                    self.reset_game()
                elif key in (pygame.K_n, pygame.K_N) or key_name == 'n':
                    # N để chọn chế độ và cấp độ mới
                    while True:
                        self.show_mode_menu()
                        if self.show_difficulty_menu():
                            break
                    self.reset_game()
                elif key == pygame.K_ESCAPE:
                    return False
                # Manual mode controls
                elif self.mode == 'MANUAL':
                    if key == pygame.K_UP:
                        if self.manual_direction != 'DOWN':
                            self.manual_direction = 'UP'
                    elif key == pygame.K_DOWN:
                        if self.manual_direction != 'UP':
                            self.manual_direction = 'DOWN'
                    elif key == pygame.K_LEFT:
                        if self.manual_direction != 'RIGHT':
                            self.manual_direction = 'LEFT'
                    elif key == pygame.K_RIGHT:
                        if self.manual_direction != 'LEFT':
                            self.manual_direction = 'RIGHT'
        return True

    def run(self):
        """Main game loop"""
        running = True
        while running:
            running = self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(self.current_fps)
        
        pygame.quit()
        sys.exit()


if __name__ == '__main__':
    game = SnakeGame()
    game.run()
