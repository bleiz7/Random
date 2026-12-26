import random
from colorama import init, Fore, Style

init()

attempts = 0
points = input(Fore.GREEN + "Выберете кольчество чисел 20/50/100 ")
level = input("Выберете уровень сложности (1✮/ 2✮) ")

if  points == "20" and level == "1":
    secret = random.randint(1, 20)

    print("")
    print("Я загадал число от 1 до 20")
    print("")
    print("Вы выбрали слолжность с подсказками")
    print("")
    print("У вас 10 попыток!")
    print("")

    while True:
        guess = int(input("Ваш вариант: "))
        attempts += 1

        if secret % 2 == 0:
            if guess < secret:
                print("Больше! Число делится на 2!")
            elif guess > secret:
                print("Меньше! Число делится на 2!")
            else:
                print("Правильно! это число:", Fore.RED + str(guess),Style.RESET_ALL, Fore.GREEN + "Вы угадали за",Style.RESET_ALL, Fore.RED + str(attempts),Style.RESET_ALL, Fore.GREEN + "попыток.")


        if secret % 2 != 0:
            if guess < secret:
                print("Больше! Число не делится на 2!")
            elif guess > secret:
                print("Меньше! Число не делится на 2!")
            else:
                print("Правильно! это число:", Fore.RED + str(guess),Style.RESET_ALL, Fore.GREEN + "Вы угадали за",Style.RESET_ALL, Fore.RED + str(attempts),Style.RESET_ALL, Fore.GREEN + "попыток.")
                break

        if attempts == 10:
            print("»»————- Попытки закончились ————-««")
            break



if points == "50" and level == "1":
    secret = random.randint(1, 50)

    print("")
    print("Я загадал число от 1 до 50")
    print("")
    print("Вы выбрали слолжность с подсказками")
    print("")
    print("У вас 20 попыток!")
    print("")

    while True:
        guess = int(input("Ваш вариант: "))
        attempts += 1

        if secret % 2 == 0:
            if guess < secret:
                print("Больше! Число делится на 2!")
            elif guess > secret:
                print("Меньше! Число делится на 2!")
            else:
                print("Правильно! это число:", Fore.RED + str(guess),Style.RESET_ALL, Fore.GREEN + "Вы угадали за",Style.RESET_ALL, Fore.RED + str(attempts),Style.RESET_ALL, Fore.GREEN + "попыток.")

        if secret % 2 != 0:
            if guess < secret:
                print("Больше! Число не делится на 2!")
            elif guess > secret:
                print("Меньше! Число не делится на 2!")
            else:
                print("Правильно! это число:", Fore.RED + str(guess),Style.RESET_ALL, Fore.GREEN + "Вы угадали за",Style.RESET_ALL, Fore.RED + str(attempts),Style.RESET_ALL, Fore.GREEN + "попыток.")
                break

        if attempts == 20:
            print("»»————- Попытки закончились ————-««")
            break



if points == "100" and level == "1":
    secret = random.randint(1, 100)

    print("")
    print("Я загадал число от 1 до 100")
    print("")
    print("Вы выбрали слолжность с подсказками")
    print("")
    print("У вас 30 попыток!")
    print("")

    while True:
        guess = int(input("Ваш вариант: "))
        attempts += 1

        if secret % 2 == 0:
            if guess < secret:
                print("Больше! Число делится на 2!")
            elif guess > secret:
                print("Меньше! Число делится на 2!")
            else:
                print("Правильно! это число:", Fore.RED + str(guess),Style.RESET_ALL, Fore.GREEN + "Вы угадали за",Style.RESET_ALL, Fore.RED + str(attempts),Style.RESET_ALL, Fore.GREEN + "попыток.")

        if secret % 2 != 0:
            if guess < secret:
                print("Больше! Число не делится на 2!")
            elif guess > secret:
                print("Меньше! Число не делится на 2!")
            else:
                print("Правильно! это число:", Fore.RED + str(guess),Style.RESET_ALL, Fore.GREEN + "Вы угадали за",Style.RESET_ALL, Fore.RED + str(attempts),Style.RESET_ALL, Fore.GREEN + "попыток.")
                break

        if attempts == 30:
            print("»»————- Попытки закончились ————-««")
            break


if points == "20" and level == "2":
    secret = random.randint(1, 20)

    print("")
    print("Я загадал число от 1 до 20")
    print("")
    print("Вы выбрали слолжность без подсказок")
    print("")
    print("У вас 5 попыток!")
    print("")

    while True:
        guess = int(input("Ваш вариант: "))
        attempts += 1


        if guess != secret:
            print("Неверно!")
        else:
            print("Правильно! это число:", Fore.RED + str(guess),Style.RESET_ALL, Fore.GREEN + "Вы угадали за",Style.RESET_ALL, Fore.RED + str(attempts),Style.RESET_ALL, Fore.GREEN + "попыток.")
            break

        if attempts == 5:
            print("»»————- Попытки закончились ————-««")
            break



if points == "50" and level == "2":
    secret = random.randint(1, 50)

    print("")
    print("Я загадал число от 1 до 50")
    print("")
    print("Вы выбрали слолжность без подсказок")
    print("")
    print("У вас 10 попыток!")
    print("")

    while True:
        guess = int(input("Ваш вариант: "))
        attempts += 1

        if guess != secret:
            print("Неверно!")
        else:
            print("Правильно! это число:", Fore.RED + str(guess),Style.RESET_ALL, Fore.GREEN + "Вы угадали за",Style.RESET_ALL, Fore.RED + str(attempts),Style.RESET_ALL, Fore.GREEN + "попыток.")
            break

        if attempts == 10:
            print("»»————- Попытки закончились ————-««")
            break


if points == "100" and level == "2":
    print("")
    print("»»————- Данный уровень слишком сложен для 100 чисел ————-««")
