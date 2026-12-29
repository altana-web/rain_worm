# src/achievement_checker.py

class AchievementChecker:
    def __init__(self, achievement_system):
        """
        :param achievement_system: Экземпляр AchievementSystem
        """
        self.ach_sys = achievement_system

    def on_apple_eaten(self, total_apples):
        """Вызывается при съедании яблока"""
        return self.ach_sys.check_achievement("apple_gourmet", total_apples)

    def on_skin_bought(self):
        """Вызывается при покупке любого скина"""
        return self.ach_sys.check_achievement("first_buyer")

    def on_mode_played(self, mode_id):
        """Вызывается при выборе режима в меню"""
        return self.ach_sys.check_achievement("traveler", mode_id)