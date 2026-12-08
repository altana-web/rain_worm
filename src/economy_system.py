class EconomySystem:
    COINS_PER_APPLE = 5  # 5 монет за каждое яблоко
    
    def __init__(self, data_manager):
        """
        :param data_manager: Экземпляр DataManager для доступа к сохранениям
        """
        self.dm = data_manager

    def earn_coins(self, amount=COINS_PER_APPLE):
        """Начисляет монеты за съеденное яблоко"""
        self.dm.add_coins(amount)
        print(f"Получено {amount} монет! Баланс: {self.dm.get_coins()}")

    def can_afford(self, price):
        """Проверяет, хватает ли монет на покупку"""
        return self.dm.get_coins() >= price

    def buy_skin(self, skin_id, price):
        """
        Пытается купить скин.
        :return: True если покупка успешна, False иначе
        """
        if not self.can_afford(price):
            print(f" Недостаточно монет! Нужно: {price}, Есть: {self.dm.get_coins()}")
            return False
            
        if skin_id in self.dm.data.get("owned_skins", []):
            print(f"Скин '{skin_id}' уже куплен!")
            return False
            
        # Списываем деньги и добавляем скин
        self.dm.buy_skin(skin_id, price)
        print(f" Скин '{skin_id}' успешно куплен за {price} монет!")
        return True

    def select_skin(self, skin_id):
        """Выбирает активный скин (если он куплен)"""
        if self.dm.set_active_skin(skin_id):
            print(f"Выбран скин: {skin_id}")
            return True
        else:
            print(f"Скин '{skin_id}' не куплен или не существует!")
            return False