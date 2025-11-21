while True:
    try:
        user_input = input("Введіть число: ").strip()
        
        num = int(user_input)
        
        factorial = 1
        
        if num < 0:
            print("Факторіал не існує для від'ємних чисел.")
        elif num == 0:
            print("Факторіал 0 дорівнює 1")
        else:
            for i in range(1, num + 1):
                factorial = factorial * i
            
            print(f"Факторіал числа {num} дорівнює {factorial}")
        
        print() 
    except ValueError:
        print("Помилка! Введіть коректне число")
        print()
    except KeyboardInterrupt:
        print("\nПрограму завершено.")
        break