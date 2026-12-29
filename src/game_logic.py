# src/game_logic.py
from src.lives_system import LivesSystem
from src.config import GAME_MODES
from src.economy_system import EconomySystem
from src.achievements import AchievementSystem
from src.achievement_checker import AchievementChecker

class GameSession:
    def __init__(self, mode_id="rainy_day", data_manager=None):
        self.mode = GAME_MODES.get(mode_id, GAME_MODES["rainy_day"])
        self.lives_system = LivesSystem(max_lives=3)
        self.score = 0
        self.apples_eaten = 0
        
        # Инициализация подсистем только если передан менеджер данных
        if data_manager:
            self.economy = EconomySystem(data_manager)
            self.achievements = AchievementSystem(data_manager)
            self.ach_checker = AchievementChecker(self.achievements)
        else:
            self.economy = None
            self.achievements = None
            self.ach_checker = None
            
        print(f" Режим: {self.mode['name']}")
        print(f" Объекты на поле: {self.mode['drops']} {self.mode['suns']} {self.mode['apples']}")

    def simulate_sun_collision(self):
        """Симуляция столкновения с солнышком"""
        print("\n Столкновение с солнышком!")
        return self.lives_system.take_damage()

    def simulate_water_drop_collection(self):
        """Симуляция сбора капельки воды"""
        print("\nСобрана капелька воды!")
        self.lives_system.heal()

    def simulate_apple_eaten(self):
        """Симуляция съедания яблока"""
        self.apples_eaten += 1
        self.score += 5
        
        # Начисление монет (Этап 2)
        if self.economy:
            self.economy.earn_coins()
            
        # Проверка достижений (Этап 4)
        if self.ach_checker:
            self.ach_checker.on_apple_eaten(self.apples_eaten)
            
        print(f"Яблоко съедено! Счет: {self.score}")

    def get_status(self):
        return {
            "lives": self.lives_system.get_lives(),
            "score": self.score,
            "is_game_over": self.lives_system.is_game_over
        }