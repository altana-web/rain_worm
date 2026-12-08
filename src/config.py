#Константы игры
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 20
FPS = 10
COINS_PER_APPLE = 5  # Из ТЗ: 5 монет за яблоко
MAX_LIVES = 3 # Максимум жизней

#Палитры цветов (заглушки, ПОТОМ ЗАМЕНИТЬ на HEX из Figma)
# ИЗМНИТЬ ПОТОМ
COLORS_LIGHT = {
    "background": (240, 240, 240),
    "snake": (70, 190, 70),
    "apple": (220, 50, 50),
    "sun": (255, 200, 0),
    "drop": (50, 150, 255),
    "text": (30, 30, 30),
    "ui_panel": (255, 255, 255)
}

COLORS_DARK = {
    "background": (30, 30, 30),
    "snake": (100, 220, 100),
    "apple": (255, 80, 80),
    "sun": (255, 220, 50),
    "drop": (80, 180, 255),
    "text": (240, 240, 240),
    "ui_panel": (50, 50, 50)
}

#Конфигурация режимов сложности 
GAME_MODES = {
    "rainy_day": {
        "name": "Дождливый день",
        "drops": 3, # Капельки воды
        "suns": 1, # Солнышки
        "apples": 1, # Яблоки одновременно
        "description": "Часто можно вернуть жизнь"
    },
    "desert": {
        "name": "Пустыня",
        "drops": 0,
        "suns": 3,
        "apples": 1,
        "description": "Жизни не восстановить"
    },
    "garden": {
        "name": "Садик",
        "drops": 1,
        "suns": 1,
        "apples": 3,
        "description": "Много еды, быстрый рост"
    },
    "underground": {
        "name": "Под землёй",
        "drops": 0,
        "suns": 0,
        "apples": 1,
        "description": "Опасность только от стен и хвоста"
    }
}

#Список доступных скинов (для магазина) 
# ИЗМНИТЬ ПОТОМ
SKINS_CATALOG = [
    {"id": "default", "name": "Классический", "price": 0},
    {"id": "pink", "name": "Розовый червячок", "price": 50},
    {"id": "golden", "name": "Золотой", "price": 150},
    {"id": "neon", "name": "Неоновый", "price": 300}
]