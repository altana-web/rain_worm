import random

class MazeGenerator:
    def __init__(self, width=15, height=15):
        """
        :param width: Ширина лабиринта (должно быть нечетное число)
        :param height: Высота лабиринта (должно быть нечетное число)
        """
        # Убедимся, что размеры нечетные (нужно для алгоритма)
        self.width = width if width % 2 == 1 else width + 1
        self.height = height if height % 2 == 1 else height + 1
        
        # 1 = стена, 0 = проход
        self.grid = [[1 for _ in range(self.width)] for _ in range(self.height)]
        
    def generate(self):
        """Генерирует лабиринт и возвращает сетку"""
        start_x, start_y = 1, 1
        self.grid[start_y][start_x] = 0
        
        stack = [(start_x, start_y)]
        
        while stack:
            x, y = stack[-1]
            
            # Находим непосещенных соседей через 2 клетки
            neighbors = []
            for dx, dy in [(0, -2), (0, 2), (-2, 0), (2, 0)]:
                nx, ny = x + dx, y + dy
                if 0 < nx < self.width - 1 and 0 < ny < self.height - 1:
                    if self.grid[ny][nx] == 1:
                        neighbors.append((nx, ny, dx // 2, dy // 2))
            
            if neighbors:
                # Выбираем случайного соседа
                nx, ny, wx, wy = random.choice(neighbors)
                
                # Убираем стену между текущей клеткой и соседом
                self.grid[y + wy][x + wx] = 0
                self.grid[ny][nx] = 0
                
                stack.append((nx, ny))
            else:
                # Тупик — возвращаемся назад
                stack.pop()
                
        # Устанавливаем старт и финиш
        self.start = (1, 1)
        self.end = (self.width - 2, self.height - 2)
        self.grid[self.end[1]][self.end[0]] = 0
        
        return self.grid
    
    def is_valid_move(self, x, y):
        """Проверяет, можно ли перейти в клетку (x, y)"""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x] == 0
        return False
    
    def get_start_pos(self):
        return self.start
    
    def get_end_pos(self):
        return self.end