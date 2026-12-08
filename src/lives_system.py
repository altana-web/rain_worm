class LivesSystem:
    def __init__(self, max_lives=3):
        """
        :param max_lives: Максимальное количество жизней (3)
        """
        self.max_lives = max_lives
        self.current_lives = max_lives
        self.is_game_over = False

    def take_damage(self):
        """Вызывается при столкновении с солнышком"""
        if self.current_lives > 0:
            self.current_lives -= 1
            print(f"Потеряна жизнь.... Осталось: {self.current_lives}")
            
            if self.current_lives == 0:
                self.is_game_over = True
                print("Игра окончена! Жизни закончились")
            return True # Урон прошел
        return False # Урона не было (уже 0 жизней)

    def heal(self):
        """Вызывается при съедании капельки воды"""
        if self.current_lives < self.max_lives:
            self.current_lives += 1
            print(f"Жизнь восстановлена! Теперь: {self.current_lives}")
            return True # Лечение прошло
        else:
            print("Жизни уже полные!")
            return False # Лечения не было

    def reset(self):
        """Сброс жизней при начале новой игры"""
        self.current_lives = self.max_lives
        self.is_game_over = False
        print("Жизни сброшены")

    def get_lives(self):
        """Возвращает текущее число жизней для UI"""
        return self.current_lives