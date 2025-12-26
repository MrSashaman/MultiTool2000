import random


LOGIN = "Admin"
PASSWORD = "root"


def auth():
    if input("Введите логин: ") != LOGIN:
        return False
    if input("Введите пароль: ") != PASSWORD:
        return False
    print(f"Приветствую вас, {LOGIN}!")
    return True


def get_two_numbers():
    while True:
        try:
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
            return a, b
        except ValueError:
            print("Введите числа!")


def calculator():
    print(f"Калькулятор BF-http{random.randint(1000, 3000)}")

    while True:
        print("\nКАЛЬКУЛЯТОР".center(30, "*"))
        print("1. Сложение")
        print("2. Вычитание")
        print("3. Умножение")
        print("4. Назад")

        choice = input("Выбор: ")

        if choice == "4":
            return

        if choice in ("1", "2", "3"):
            a, b = get_two_numbers()

            if choice == "1":
                print(a + b)
            elif choice == "2":
                print(a - b)
            elif choice == "3":
                print(a * b)
        else:
            print("Неверный выбор")


def name_generator():
    letters = "qwerty"
    length = random.randint(5, 8)
    name = "".join(random.choice(letters) for _ in range(length))
    print(name)


def main_menu():
    while True:
        print("\nГЛАВНОЕ МЕНЮ".center(30, "*"))
        print("1. Калькулятор")
        print("2. Генератор имён")
        print("3. Выход")

        choice = input("Выбор: ")

        if choice == "1":
            calculator()
        elif choice == "2":
            name_generator()
        elif choice == "3":
            print("Выход")
            break
        else:
            print("Введите 1, 2 или 3")


print("Salam!")

if auth():
    main_menu()
