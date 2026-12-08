import random
from src.config import GAME_MODES

class ModeManager:
    def __init__(self, mode_id="rainy_day"):
        if mode_id not in GAME_MODES:
            raise ValueError(f"Unknown mode: {mode_id}")
        
        self.current_mode_id = mode_id
        self.mode_config = GAME_MODES[mode_id]
        print(f"Активирован режим: {self.mode_config['name']}")
        print(f"   Параметры: {self.mode_config['drops']} ☀️{self.mode_config['suns']} {self.mode_config['apples']}")

    def get_spawn_limits(self):
        """Возвращает лимиты объектов для текущего режима"""
        return {
            "drops": self.mode_config["drops"],
            "suns": self.mode_config["suns"],
            "apples": self.mode_config["apples"]
        }

    def switch_mode(self, new_mode_id):
        """Переключает режим (например, из меню выбора)"""
        if new_mode_id in GAME_MODES:
            self.current_mode_id = new_mode_id
            self.mode_config = GAME_MODES[new_mode_id]
            print(f"Режим переключен на: {self.mode_config['name']}")
            return True
        return False

    def get_all_modes(self):
        """Возвращает список всех доступных режимов для UI"""
        return {k: v["name"] for k, v in GAME_MODES.items()}