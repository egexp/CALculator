try:
    number1 = float(input("Веддите первое число: " ))
    number2 = float(input("Веддите второе число: " ))
    result = str(input("Выберите действие(+, -, *, /): "))
    if result == "+":
        print(number1 + number2)
    if result == "-":
        print(number1 - number2)
    if result == "*":
        print(number1 * number2)
    if result == "/":
        print(number1 / number2)
except ZeroDivisionError:
    print("Ты дурак совсем?")
except ValueError:
    print("Ладно 0 / 0, но ввеси букву в калькулятор это абсурд вселеннского маштаба!")