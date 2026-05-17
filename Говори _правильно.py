import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
translator = Translator()
words_by_level = {
    "easy": [
        "кошка", "собака", "лошадь", "корова", "свинья",
        "яблоко", "банан", "хлеб", "сыр", "масло",
        "солнце", "луна", "звезда", "река", "гора"
    ],
    "medium": [
        "учитель", "ученик", "учебник", "тетрадь", "ручка",
        "улица", "площадь", "мост", "здание", "метро",
        "дождь", "снег", "ветер", "гроза", "радуга"
    ],
    "hard": [
        "эксперимент", "гипотеза", "теория", "анализ", "синтез",
        "алгоритм", "программа", "интерфейс", "сервер", "протокол",
        "мотивация", "восприятие", "эмоция", "стресс", "адаптация"
    ]
}
def choose_difficulty():
    print("🎯 Выберите уровень сложности:")
    print("1. Лёгкий 😊")
    print("2. Средний 🤨")
    print("3. Сложный 😲")
    while True:
        choice = input("Введите номер (1–3): ").strip()
        if choice == '1':
            return "easy"
        elif choice == '2':
            return "medium"
        elif choice == '3':
            return "hard"
        else:
            print("❌ Неверный ввод! Введите 1, 2 или 3.")

def get_translation(word):
    try:
        translation = translator.translate(word, src='ru', dest='en')
        return translation.text.lower()
    except:
        return None

def listen_and_recognize():
    print("🎤 Говорите сейчас...")
    sample_rate = 16000
    duration = 5
    audio_data = sd.rec(
        frames=int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype=np.int16
    )
    sd.wait()
    wav.write('temp.wav', sample_rate, audio_data)
    recognizer = sr.Recognizer()
    with sr.AudioFile('temp.wav') as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language='en-US')
        print(f"🗣️ Вы сказали: {text}")
        return text.lower()
    except:
        print("🚫 Не удалось распознать речь")
        return None

def play_game():
    difficulty = choose_difficulty()
    max_mistakes = 3
    score = 0
    mistakes = 0
    total_words = 0
    correct_answers = 0
    streak = 0
    print(f"\n🎉 Уровень '{difficulty}' выбран! У вас {max_mistakes} попытки на ошибку. 💪")
    print("Для выхода введите 'quit' в любой момент. 🛑\n")
    while mistakes < max_mistakes:
        lives = ['❤️'] * (max_mistakes - mistakes) + ['💔'] * mistakes
        print('Попытки: ' + ' '.join(lives))
        word = random.choice(words_by_level[difficulty])
        correct_translation = get_translation(word)
        if not correct_translation:
            continue
        total_words += 1
        print(f"\n--- 🔔 Раунд {total_words} ---")
        print(f"Слово: {word}")
        print("Переведите на английский: 🇱🇷")

        user_answer = listen_and_recognize()
        if user_answer == 'quit':
            break
        if not user_answer:
            mistakes += 1
            print(f"❌ Ошибка! Осталось попыток: {max_mistakes - mistakes}")
            streak = 0
            continue
        if user_answer == correct_translation:
            streak += 1
            base_points = 10
            bonus = 0
            if streak >= 3:
                bonus = streak * 5
                score += base_points + bonus
                print(f"✅ Правильно! 🎉 Серия из {streak} слов! 🦸‍♂️✨ Бонус: +{bonus} очков!")
            else:
                score += base_points
                print("✅ Правильно! 👍")
                if streak > 1:
                    print(f"🔥 Серия: {streak} правильных подряд!")
            correct_answers += 1  
            print(f"Очки: +{base_points} (+{bonus} бонус) — всего: {score} 🏆")
        else:
            mistakes += 1
            streak = 0
            print(f"❌ Неверно! Правильный ответ: '{correct_translation}' 🧠")
            print(f"⚠️ Ошибка! Осталось попыток: {max_mistakes - mistakes}")
    print("\n🏆 ИТОГОВАЯ СТАТИСТИКА: 🏆")
    print(f"Всего слов: {total_words} 📊")
    print(f"Правильных ответов: {correct_answers} ✅")
    print(f"Ошибок: {mistakes} ❌")
    print(f"Набрано очков: {score} 🏅")
    if total_words > 0:
        accuracy = (correct_answers / total_words) * 100
        print(f"Точность: {accuracy:.1f}% 🎯")
    else:
        print("Точность: 0% (не было попыток) 😕")
    difficulty_names = {"easy": "Лёгкий 😊", "medium": "Средний 🤨", "hard": "Сложный 😲"}
    print(f"Уровень сложности: {difficulty_names.get(difficulty, difficulty)}")
play_game()
