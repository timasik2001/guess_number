import random

def main():
    desired_number = random.randint(1, 100)
    print("Угадайте число от 1 до 100")
    while True:
        guess_number = int(input("Введите число: "))
        if desired_number == guess_number:
            print(...)
            return
        elif desired_number > guess_number:
            print(...)
        elif desired_number < guess_number:
            print(...)

if __name__ == "__main__":
    main()