from src.lives_system import LivesSystem
from src.config import GAME_MODES

class GameSession:
    def __init__(self, mode_id="rainy_day"):
        self.mode = GAME_MODES.get(mode_id, GAME_MODES["rainy_day"])
        self.lives_system = LivesSystem(max_lives=3)
        self.score = 0
        self.apples_eaten = 0
        
        print(f"Режим: {self.mode['name']}")
        print(f"Объекты на поле: {self.mode['drops']} {self.mode['suns']} {self.mode['apples']}")

    def simulate_sun_collision(self):
        """Симуляция столкновения с солнышком"""
        print("\n Столкновение с солнышком!")
        if self.lives_system.take_damage():
            # Здесь позже будет анимация мигания или звук
            pass
        return not self.lives_system.is_game_over

    def simulate_water_drop_collection(self):
        """Симуляция сбора капельки воды"""
        print("\nСобрана капелька воды!")
        self.lives_system.heal()

    def simulate_apple_eaten(self):
        """Симуляция съедания яблока"""
        self.apples_eaten += 1
        self.score += 5  # 5 монет за яблоко по ТЗ
        print(f"\n Яблоко съедено! Счет: {self.score}, Яблок: {self.apples_eaten}")

    def get_status(self):
        return {
            "lives": self.lives_system.get_lives(),
            "score": self.score,
            "is_game_over": self.lives_system.is_game_over
        }