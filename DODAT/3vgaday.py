import random

print("Кількість спроб: 7" "\n" "Число повинно бути в діапазоні від 1 до 100.")
def ask_number(prompt: str) -> int:
    while True:
        raw_value = input(prompt)
        try:
            number = int(raw_value)
        except ValueError:
            print("Будь ласка, введіть ціле число.")
            continue

        if 1 <= number <= 100:
            return number

        print("Число повинно бути в діапазоні від 1 до 100.")


def play_game() -> None:
    secret_number = random.randint(1, 100)
    max_attempts = 7

    for attempt in range(1, max_attempts + 1):
        guess = ask_number(f"Спроба {attempt} з {max_attempts}. Введіть ваше число: ")

        if guess == secret_number:
            print(f"Вітаємо! Ви вгадали число {secret_number}!")
            return

        hint = "Більше" if guess < secret_number else "Менше"
        print(hint)

    print(f"ви програли, щоб почати знову перезапустіть гру. Загадане число було {secret_number}")


if __name__ == "__main__":
    play_game()
    input("Натисніть Enter, щоб закрити програму...")

