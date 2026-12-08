import json
import os

# Путь к файлу сохранений
SAVE_FILE = "game_save.json"
SCHEMA_FILE = "backend_logic/save_schema.json" # Путь к вашему шаблону

class DataManager:
    def __init__(self):
        self.data = self._load_default_schema()
        self.load_game()

    def _load_default_schema(self):
        """Загружает структуру из save_schema.json, если файла сохранений нет"""
        try:
            with open(SCHEMA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("Warning: save_schema.json not found! Using empty dict.")
            return {}

    def load_game(self):
        """Загружает данные из файла сохранений, если он существует"""
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, 'r', encoding='utf-8') as f:
                    saved_data = json.load(f)
                    # Обновляем текущие данные сохраненными
                    self.data.update(saved_data)
                    print("Game loaded successfully!")
            except Exception as e:
                print(f"Error loading save file: {e}")
        else:
            print("No save file found. Starting fresh.")

    def save_game(self):
        """Сохраняет текущее состояние в файл"""
        try:
            with open(SAVE_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
            print("Game saved.")
        except Exception as e:
            print(f"Error saving game: {e}")

    #Методы для работы с данными (API для остальной игры)

    def add_coins(self, amount):
        self.data['coins'] += amount
        self.save_game() # Автосохранение при изменении денег

    def get_coins(self):
        return self.data.get('coins', 0)

    def buy_skin(self, skin_id, price):
        if self.get_coins() >= price and skin_id not in self.data['owned_skins']:
            self.data['coins'] -= price
            self.data['owned_skins'].append(skin_id)
            self.save_game()
            return True
        return False

    def set_active_skin(self, skin_id):
        if skin_id in self.data['owned_skins']:
            self.data['active_skin'] = skin_id
            self.save_game()
            return True
        return False

    def get_theme(self):
        return self.data.get('theme', 'light')

    def set_theme(self, theme_name):
        self.data['theme'] = theme_name
        self.save_game()