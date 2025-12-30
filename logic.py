import requests
import time
from collections import defaultdict
from translate import Translator

# Задание №5
questions = {
    'кто ты?': "Я супер-крутой-бот и мое предназначение переводить всякую дичь!",
    "сколько тебе лет": "мну нету я токо появился"
}

class TextAnalysis():   
    # Задание №1
    memory = defaultdict(list)

    def __init__(self, text, owner):
        # Задание №2
        TextAnalysis.memory[owner].append(self)
        self.text = text
        self.translation = self.__translate(self.text, "ru", "en")

        # Задание №6
        if self.text.lower() in questions.keys():
            self.response = questions[self.text.lower()]  # get the value by key [user's message text]
        else:
            self.response = self.get_answer()  # Удален дублирующий вызов

    def get_answer(self):
        # Получаем ответ на вопрос, если он не найден в словаре
        return "Я не знаю, как помочь."

    def __translate(self, text, from_lang, to_lang):
        try:
            # Задание №4
            translator = Translator(from_lang=from_lang, to_lang=to_lang)
            translation = translator.translate(text)  # Убедитесь, что метод называется правильно
            return translation
        except Exception as e:
            print(f"Ошибка перевода: {e}")  # Логирование ошибки
            return "Перевод не удался"