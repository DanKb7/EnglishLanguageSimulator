import random
import os

DICT_FILE = "MyDict.txt"

def load_dictionary():
    """Загружает словарь из файла в виде {англ: рус}."""
    dictionary = {}
    if os.path.exists(DICT_FILE):
        with open(DICT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if ":" in line:
                    eng, rus = line.split(":", 1)
                    dictionary[eng.strip()] = rus.strip()
    return dictionary

def save_word(eng, rus):
    """Добавляет новую пару в файл."""
    with open(DICT_FILE, "a", encoding="utf-8") as f:
        f.write(f"{eng}:{rus}\n")

def add_words():
    print("\n=== Добавление слов ===")
    print("Введите английское и русское слово. Чтобы закончить — введите 'готово' (в любой момент).")
    while True:
        eng = input("Английское слово (или 'готово'): ").strip()
        if eng.lower() in ("готово", "готов", "stop", "exit", ""):
            break
        rus = input("Русский перевод: ").strip()
        if not eng or not rus:
            print("❌ Оба поля должны быть заполнены.")
            continue
        save_word(eng, rus)
        print(f"✅ Добавлено: {eng} → {rus}")

def view_dictionary(dictionary):
    """Выводит весь словарь в удобном виде."""
    if not dictionary:
        print("\n📭 Словарь пуст.")
        return
    print("\n=== Ваш словарь ===")
    for i, (eng, rus) in enumerate(dictionary.items(), 1):
        print(f"{i}. {eng} → {rus}")
    print(f"\nВсего слов: {len(dictionary)}")

def mask_word(word):
    """Создаёт маску: оставляет 1–2 буквы, остальное — подчёркивания."""
    if len(word) <= 2:
        return "_" * len(word)
    masked = [word[0]] + ["_"] * (len(word) - 2) + [word[-1]]
    if len(word) > 4:
        mid_index = random.randint(1, len(word) - 2)
        masked[mid_index] = word[mid_index]
    return "".join(masked)

def run_test_1(dictionary):
    if not dictionary:
        print("Словарь пуст!")
        return 0, 0
    items = list(dictionary.items())
    random.shuffle(items)
    correct = 0
    total = len(items)
    print("\n=== Тест 1: Переведите с русского на английский ===")
    for eng, rus in items:
        answer = input(f"'{rus}' → ").strip()
        if answer == eng:
            print("✅ Верно!")
            correct += 1
        else:
            print(f"❌ Нет. Правильно: {eng}")
    return correct, total

def run_test_2(dictionary):
    if not dictionary:
        print("Словарь пуст!")
        return 0, 0
    items = list(dictionary.items())
    random.shuffle(items)
    correct = 0
    total = len(items)
    print("\n=== Тест 2: Переведите с английского на русский ===")
    for eng, rus in items:
        answer = input(f"'{eng}' → ").strip()
        if answer == rus:
            print("✅ Верно!")
            correct += 1
        else:
            print(f"❌ Нет. Правильно: {rus}")
    return correct, total

def run_test_3(dictionary):
    if not dictionary:
        print("Словарь пуст!")в
        return 0, 0
    items = list(dictionary.keys())
    random.shuffle(items)
    correct = 0
    total = len(items)
    print("\n=== Тест 3: Восстановите английское слово ===")
    for eng in items:
        masked = mask_word(eng)
        answer = input(f"{masked} → ").strip()
        if answer == eng:
            print("✅ Верно!")
            correct += 1
        else:
            print(f"❌ Нет. Правильно: {eng}")
    return correct, total

def main():
    print("🎓 Добро пожаловать в тренажёр английских слов!")
    
    # Шаг 1: Добавление слов
    add_words()
    
    # Шаг 2: Загрузка словаря
    dictionary = load_dictionary()
    if not dictionary:
        print("Нет слов для теста или просмотра. Запустите программу снова и добавьте слова.")
        return
    
    # Шаг 3: Выбор режима
    print("\nВыберите действие:")
    print("1 — Русское → Английское")
    print("2 — Английское → Русское")
    print("3 — Английское с пропусками")
    print("4 — Просмотреть весь словарь")
    
    while True:
        choice = input("Ваш выбор (1/2/3/4): ").strip()
        if choice in ("1", "2", "3", "4"):
            break
        print("Введите 1, 2, 3 или 4.")
    
    # Шаг 4: Выполнение действия
    if choice == "1":
        correct, total = run_test_1(dictionary)
        show_result(correct, total)
    elif choice == "2":
        correct, total = run_test_2(dictionary)
        show_result(correct, total)
    elif choice == "3":
        correct, total = run_test_3(dictionary)
        show_result(correct, total)
    elif choice == "4":
        view_dictionary(dictionary)

def show_result(correct, total):
    print("\n" + "="*40)
    print(f"РЕЗУЛЬТАТ: {correct} из {total}")
    if total > 0:
        percent = correct / total * 100
        print(f"Процент правильных ответов: {percent:.1f}%")
    print("="*40)

if __name__ == "__main__":
    main()