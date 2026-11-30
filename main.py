#основы алгоритмизации и программирования
# ctrl + / - автоматическое комментирование
# print('Hello world!')
# name = input("кракозябра: ")
# print(name)

# age = 28
# course = 3.5
# is_student = True

# print(type(age))
# print(type(course))
# print(type(is_student))

# арифметика
# a = int(input('a: '))
# b = int(input('b: '))
# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)
# print(a % b)
# print(a // b) #целочисленное деление
# преобразование типов - int(), float(), str()
c = None #создает переменную, но ничего в нее не записывает

# age = int(input('Введите ваш возраст'))
# if age <= 18: ## условным конструкциям в питоне не нужны скобки, но после условия обязательно должны стоять 4 пробела(иначе работать не будет)
#     print("Несовершеннолетний")
# elif age >= 0 & age >= 18:
#     print("Совершеннолетний")
# else:
#     print("Некорректный возраст!!!")


# операторы сравнения: >, <, >=, <=, ==, !=
# логические операторы: and, or, not

score = int(input("Введите ваши балы: "))
if score >= 90:
    print("Отлично")
elif score >= 75:
    print("Хорошо")
elif score >= 60:
    print("Удолитворительно")
else:
    print("Неудовлетворительно")

age = 25
if age >= 18 and age <=30:
    print("Молодой человрек")

day = input('Введиет день недели: ')
if day == 'суббота' or day =='воскресенье':
    print ('выходной')


#Проверка возраста
age2 = input("Введите возраст")
if age2 < 7:
    print("Дошкольник")
if age2 >= 7 and age2 < 18:
    print("Школьник")
if age2 >= 18 and age2 < 23:
    print("Военнообязанный")
else: print("Взрослый")