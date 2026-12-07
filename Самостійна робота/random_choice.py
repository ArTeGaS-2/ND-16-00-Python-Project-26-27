import random

names = [
    "Назар",
    "Єгор",
    "Роман",
    "Ліда",
    "Саша",
    "Даня",
    "Ростислав",
    "Максік"
]

remaining = []

while True:
    input("Натисни Enter для вибору...")

    if not remaining:
        remaining = names.copy()
        random.shuffle(remaining)
        print("\n🔄 Нове коло!")

    name = remaining.pop()
    print(f"🎯 Обрано: {name}")
    print(f"Залишилось: {len(remaining)}\n")