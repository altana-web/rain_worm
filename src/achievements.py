class AchievementSystem:
    def __init__(self, data_manager):
        """
        :param data_manager: Экземпляр DataManager для доступа к сохранениям
        """
        self.dm = data_manager
        # Загружаем достижения из сохранений или создаем дефолтные
        self.achievements = self.dm.data.get("achievements", {
            "apple_gourmet": {"name": "Яблочный гурман", "desc": "Съесть 100 яблок за игру", "progress": 0, "target": 100, "unlocked": False},
            "first_buyer": {"name": "Покупатель", "desc": "Купить первый скин", "unlocked": False},
            "traveler": {"name": "Путешественник", "desc": "Сыграть во всех режимах", "modes_played": [], "total_modes": 4, "unlocked": False}
        })

    def check_achievement(self, ach_id, current_value=None):
        """Проверяет условие достижения и обновляет прогресс"""
        if ach_id not in self.achievements or self.achievements[ach_id]["unlocked"]:
            return False

        ach = self.achievements[ach_id]
        
        # Логика проверки зависит от типа достижения
        if ach_id == "apple_gourmet":
            ach["progress"] = current_value
            if ach["progress"] >= ach["target"]:
                self._unlock(ach_id)
                return True
                
        elif ach_id == "first_buyer":
            # Проверяется при покупке скина через DataManager
            pass
            
        elif ach_id == "traveler":
            if current_value and current_value not in ach["modes_played"]:
                ach["modes_played"].append(current_value)
                if len(ach["modes_played"]) >= ach["total_modes"]:
                    self._unlock(ach_id)
                    return True
                    
        return False

    def _unlock(self, ach_id):
        """Разблокирует достижение и сохраняет"""
        self.achievements[ach_id]["unlocked"] = True
        self.dm.save_game()  # Автосохранение при разблокировке
        print(f"🏆 Достижение разблокировано: {self.achievements[ach_id]['name']}!")

    def get_all(self):
        """Возвращает все достижения для отображения в UI"""
        return self.achievements