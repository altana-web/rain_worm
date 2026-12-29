# src/main.py
import sys
import os

# Добавляем корневую папку проекта в пути поиска
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data_manager import DataManager
from src.config import GAME_MODES, COLORS_LIGHT, COLORS_DARK
from src.achievements import AchievementSystem
from src.game_logic import GameSession
from src.economy_system import EconomySystem 
from src.mode_manager import ModeManager
from src.mini_games.maze_generator import MazeGenerator

def main():
    print("Запуск 'Дождевой червячок'...")
    
    # --- ИНИЦИАЛИЗАЦИЯ СИСТЕМ ---
    dm = DataManager()
    print(f"Монеты: {dm.get_coins()} | Тема: {dm.get_theme()}")
    
    achievements = AchievementSystem(dm)
    print(f"Достижений разблокировано: {sum(1 for a in achievements.get_all().values() if a.get('unlocked'))}")
    
    print(f"Доступно режимов: {len(GAME_MODES)}")
    for mode_id, params in GAME_MODES.items():
        print(f" - {params['name']}: {params['drops']} {params['suns']} {params['apples']}")

    print("\nБэкенд-модули загружены успешно!")
    print("="*40)

    # --- ТЕСТ 1: ИГРОВАЯ ЛОГИКА (ЖИЗНИ) ---
    print("ТЕСТ 1: СИСТЕМА ЖИЗНЕЙ (Режим: Садик)")
    print("="*40)
    session = GameSession(mode_id="garden", data_manager=dm)
    session.simulate_apple_eaten()      
    session.simulate_sun_collision()    
    session.simulate_sun_collision()    
    session.simulate_apple_eaten()      
    session.simulate_sun_collision()    
    
    status = session.get_status()
    print(f"\nИтог теста 1: Жизни={status['lives']}, Счет={status['score']}, Конец игры={status['is_game_over']}")
    print("-"*40)

    # --- ТЕСТ 2: ЭКОНОМИКА И МАГАЗИН ---
    print("\nТЕСТ 2: ЭКОНОМИКА И МАГАЗИН")
    print("="*40)
    eco = EconomySystem(dm) 
    
    eco.earn_coins()      # +5 монет
    eco.earn_coins()      # +5 монет
    eco.earn_coins()      # +5 монет
    
    eco.buy_skin("golden", 150) # Должна быть ошибка
    eco.buy_skin("pink", 10)    # Должна пройти
    eco.select_skin("pink")
    
    print(f"\n Итог теста 2: Баланс={dm.get_coins()}, Активный скин={dm.data.get('active_skin')}")
    print("="*40)

    # --- ТЕСТ 3: РЕЖИМЫ СЛОЖНОСТИ ---
    print("\nТЕСТ 3: РЕЖИМЫ СЛОЖНОСТИ")
    print("="*40)
    mm = ModeManager("desert")
    limits = mm.get_spawn_limits()
    print(f"Лимиты для Пустыни: {limits}")
    
    mm.switch_mode("garden")
    limits = mm.get_spawn_limits()
    print(f"Лимиты для Садика: {limits}")
    print(f"Все режимы: {mm.get_all_modes()}")

    # --- ТЕСТ 4: ДОСТИЖЕНИЯ (Интеграция) ---
    print("\nТЕСТ 4: ИНТЕГРАЦИЯ ДОСТИЖЕНИЙ")
    print("="*40)
    # Используем ту же сессию или создаем новую для чистоты
    test_session = GameSession(mode_id="rainy_day", data_manager=dm)
    # Симулируем сбор яблок (ачивка требует 100, но проверим счетчик)
    for i in range(3):
        test_session.simulate_apple_eaten()
        
    all_achs = test_session.achievements.get_all()
    print(f" Прогресс 'Яблочный гурман': {all_achs['apple_gourmet']['progress']}/100")

    # --- ТЕСТ 5: ГЕНЕРАТОР ЛАБИРИНТА ---
    print("\n" + "="*40)
    print("ТЕСТ 5: МИНИ-ИГРА ЛАБИРИНТ")
    print("="*40)
    
    maze = MazeGenerator(width=11, height=11)
    grid = maze.generate()
    
    print(f" Размер: {maze.width}x{maze.height}")
    print(f" Старт: {maze.get_start_pos()} | Финиш: {maze.get_end_pos()}")
    
    # Визуализация в консоли
    print("\nВизуализация лабиринта:")
    symbols = {0: "", 1: ""}
    for row in grid:
        print("".join(symbols[cell] for cell in row))
        
    # Проверка валидности хода
    test_x, test_y = 1, 1
    print(f"\nМожно ли встать на ({test_x}, {test_y})? {maze.is_valid_move(test_x, test_y)}")

if __name__ == "__main__":
    main()