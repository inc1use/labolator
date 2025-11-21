def draw_tree(height: int) -> None:
    for level in range(height):
        stars = "*" * (2 * level + 1)
        padding = " " * (height - level - 1)
        print(f"{padding}{stars}")


def main() -> None:
    try:
        height = int(input("Введіть висоту ялинки: "))
        if height <= 0:
            raise ValueError
    except ValueError:
        print("Будь ласка, введіть додатне ціле число.")
        return

    draw_tree(height)
    input("Натисніть клавішу, щоб закрити програму...")


if __name__ == "__main__":
    main()

