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

def main():
    print("Запуск 'Дождевой червячок'...")
    
    #  ИНИЦИАЛИЗАЦИЯ СИСТЕМ (ОДИН РАЗ В НАЧАЛЕ)
    
    # 1. Менеджер данных (создает dm, который нужен всем остальным)
    dm = DataManager()
    print(f" Монеты: {dm.get_coins()} | Тема: {dm.get_theme()}")
    
    # 2. Система достижений
    achievements = AchievementSystem(dm)
    print(f"Достижений разблокировано: {sum(1 for a in achievements.get_all().values() if a.get('unlocked'))}")
    
    # 3. Проверка конфигурации режимов
    print(f"Доступно режимов: {len(GAME_MODES)}")
    for mode_id, params in GAME_MODES.items():
        print(f"   - {params['name']}: {params['drops']} {params['suns']} {params['apples']}")

    print("\nБэкенд-модули загружены успешно!")
    print("="*40)

    # ТЕСТ 1: ИГРОВАЯ ЛОГИКА (ЖИЗНИ) 
    print("ТЕСТ 1: СИСТЕМА ЖИЗНЕЙ (Режим: Пустыня)")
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

    # ТЕСТ 2: ЭКОНОМИКА И МАГАЗИН
    print("\nТЕСТ 2: ЭКОНОМИКА И МАГАЗИН")
    print("="*40)
    
    # Создаем экземпляр экономики, передавая ему ТОТ ЖЕ dm
    eco = EconomySystem(dm) 
    
    eco.earn_coins()# +5 монет
    eco.earn_coins()# +5 монет (всего 10)
    eco.earn_coins()# +5 монет (всего 15)
    
    # Попытка купить дорогой скин (должна失败)
    eco.buy_skin("golden", 150) 
    
    # Покупка доступного скина (должна succeed)
    eco.buy_skin("pink", 10) 
    
    # Выбор скина
    eco.select_skin("pink")
    
    print(f"\nИтог теста 2: Баланс={dm.get_coins()}, Активный скин={dm.data.get('active_skin')}")
    print("="*40)
    print("\n Ожидание интеграции с Pygame UI...")
    print("\n" + "="*40)
print("ТЕСТ 3: РЕЖИМЫ СЛОЖНОСТИ")
print("="*40)

mm = ModeManager("desert")
limits = mm.get_spawn_limits()
print(f"Лимиты для Пустыни: {limits}")

mm.switch_mode("garden")
limits = mm.get_spawn_limits()
print(f"Лимиты для Садика: {limits}")

print(f"Все режимы: {mm.get_all_modes()}")



if __name__ == "__main__":
    main()