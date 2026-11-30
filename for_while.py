#циклы - for while
# for i in range(6): #range дает нам список(в него мы можем передать ло 3 аргументов)
#     print("Hello")
#     print(i)

# for i in range(1, 6):
#     print(i)

# for i in range(20, -1, -1): # 1. с чего начинаем, 2. до куда не включительно идем. 3. шаг
#     print(i)

# for i in range(3, 31, 3):
#     print(i)

while True:
    user_input = (input("Введите число: "))
    try:
        number = int(user_input)
    except ValueError:
        print("вы ввели не число")
        continue
    
    if number == 0: 
        print("нуль")
        break
    print(f"Вы ввели число {number}")
    
        