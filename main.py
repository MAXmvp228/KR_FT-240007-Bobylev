import os

class Car:
    def __init__(self, brand="", model="", engine_power=0.0):
        self.brand = brand
        self.model = model
        self.engine_power = engine_power

    def __str__(self):
        return f"{self.brand:15} {self.model:15} {self.engine_power:5.1f}"


def load_from_file(filename="cars.txt"):
    #Загрузка данных из текстового файла
    cars = []

    if not os.path.exists(filename):
        print(f"Файл '{filename}' не найден.")
        return cars

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split()
                    if len(parts) >= 3:
                        try:
                            brand = parts[0]
                            model = parts[1]
                            engine_power = float(parts[2])
                            cars.append(Car(brand, model, engine_power))
                        except ValueError:
                            print(f"Ошибка в строке: {line}")
                    else:
                        print(f"Неверное количество данных в строке: {line}")
        print(f"Загружено {len(cars)} автомобилей из файла.")
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")

    return cars

def save_to_file(cars, filename="cars.txt"):
    #Сохранение данных в текстовый файл
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for car in cars:
                file.write(f"{car.brand} {car.model} {car.engine_power}\n")
        print(f"Данные сохранены.")
    except Exception as e:
        print(f"Ошибка при сохранении файла: {e}")

def display_all_cars(cars):
    #Вывод всех автомобилей
    if not cars:
        print("Список автомобилей пуст.")
        return

    print(f" ВСЕ АВТОМОБИЛИ ({len(cars)} ШТ.) ")
    print(f"   {'Марка':15} {'Модель':15} {'Мощность'}")

    for i, car in enumerate(cars, 1):
        print(f"{i}. {car}")

    print()

def add_car(cars):
    #Добавление новых автомобилей вручную
    print("\n ДОБАВЛЕНИЕ НОВЫХ АВТОМОБИЛЕЙ ")
    while True:
        try:
            n=int(input("Введите количество добавляемых автомобилей: "))
            if n < 1:
                print("Количество должно быть больше 0!")
                continue
            break
        except ValueError:
            print("Ошибка! Введите число.")

    while n:
        n-=1
        brand = input("Введите марку автомобиля: ").strip()
        model = input("Введите модель автомобиля: ").strip()
        while True:
            try:
                engine_power = float(input("Введите мощность двигателя (л.с.): "))
                if engine_power <= 0:
                    print("Мощность должна быть положительным числом!")
                    continue
                break
            except ValueError:
                print("Ошибка! Введите число.")

        cars.append(Car(brand, model, engine_power))
        print(f"Автомобиль '{brand} {model}' успешно добавлен!")

def search_by_field(cars):
    #Поиск автомобилей по текстовому полю
    if not cars:
        print("Список автомобилей пуст.")
        return

    print("\n ПОИСК АВТОМОБИЛЕЙ ")
    print("1. По марке")
    print("2. По модели")
    print("3. По мощности")

    while True:
        try:
            choice = int(input("Выберите порядок сортировки (1-3): "))
            if choice not in [1, 2, 3]:
                print("Неверный выбор!")
            else:
                break
        except ValueError:
            print("Ошибка! Введите число.")

    search_term = str(input("Введите поисковый запрос: ")).strip().lower()
    if choice == 3:
        while True:
            try:
                search_term = float(search_term)
                if search_term <= 0:
                    print("Мощность должна быть положительным числом!")
                    search_term = float(input("Введите поисковый запрос: "))
                    continue
                break
            except ValueError:
                print("Ошибка! Введите число.")
                search_term = float(input("Введите поисковый запрос: "))

    results = []
    for car in cars:
        if choice == 1:
            field = car.brand.lower()
        elif choice == 2:
            field =car.model.lower()
        else:
            field = car.engine_power

        if search_term == field:
            results.append(car)

    if not results:
        print("Автомобили не найдены.")
    else:
        print(f"\nНайдено {len(results)} автомобилей:")
        print(f"{'Марка':15} {'Модель':15} {'Мощность':10}")
        for car in results:
            print(car)

def sort_by_engine_power(cars):
    #Сортировка автомобилей по мощности
    if not cars:
        print("Список автомобилей пуст.")
        return

    print("\n СОРТИРОВКА ПО МОЩНОСТИ ")
    print("1. По возрастанию")
    print("2. По убыванию")

    while True:
        try:
            choice = int(input("Выберите порядок сортировки (1-2): "))
            if choice not in [1, 2]:
                print("Неверный выбор!")
            else:
                break
        except ValueError:
            print("Ошибка! Введите число.")

    if choice == 1:
        cars.sort(key=lambda x: x.engine_power)
        print("Сортировка по возрастанию мощности выполнена.")
    else:
        cars.sort(key=lambda x: x.engine_power, reverse=True)
        print("Сортировка по убыванию мощности выполнена.")


cars = []
# Автоматическая загрузка при старте
cars = load_from_file()

while True:
    #Вывод меню программы
    print(" ПРОГРАММА УПРАВЛЕНИЯ ДАННЫМИ ОБ АВТОМОБИЛЯХ ")
    print("1. Загрузить данные из файла")
    print("2. Добавить новый автомобиль")
    print("3. Просмотреть все автомобили")
    print("4. Поиск автомобилей")
    print("5. Сортировка по мощности двигателя")
    print("6. Сохранить данные в файл")
    print("0. Выход")

    try:
        choice = int(input("Выберите действие (0-6): "))
    except ValueError:
        print("Ошибка! Введите число от 0 до 6.")
        continue

    if choice == 0:
        print("Выход из программы. До свидания!")
        break
    elif choice == 1:
        cars = load_from_file()
    elif choice == 2:
        add_car(cars)
    elif choice == 3:
        display_all_cars(cars)
    elif choice == 4:
        search_by_field(cars)
    elif choice == 5:
        sort_by_engine_power(cars)
    elif choice == 6:
        save_to_file(cars)
    else:
        print("Неверный выбор! Попробуйте снова.")