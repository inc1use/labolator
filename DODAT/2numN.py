def is_prime(num: int) -> bool:
    """Return True if num is a prime number (>=2)."""
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    limit = int(num ** 0.5) + 1
    for divisor in range(3, limit, 2):
        if num % divisor == 0:
            return False
    return True



def main() -> None:
    print("Програма шукає прості числа від 2 до N. "
          "Щоб завершити, закрийте вікно або натисніть Ctrl+C.")

    while True:
        raw_value = input("Введіть число: ").strip()

        if not raw_value:
            print("Введення не може бути порожнім. Спробуйте ще раз.")
            continue

        try:
            n = int(raw_value)
        except ValueError:
            print("Потрібно ввести ціле число.")
            continue

        if n < 2:
            print("Число має бути не менше 2.")
            continue

        primes = [str(i) for i in range(2, n + 1) if is_prime(i)]
        if primes:
            print("Прості числа від 2 до N:", " ".join(primes))
        else:
            print("У вказаному діапазоні немає простих чисел.")


if __name__ == "__main__":
    main()

