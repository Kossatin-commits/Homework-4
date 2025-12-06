
documents = [
    {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
    {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
    {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]

directories = {
    '1': ['2207 876234', '11-2'],
    '2': ['10006'],
    '3': []
}

def get_owner(doc_number: str):
    for doc in documents:
        if doc['number'] == doc_number:
            return doc['name']
    return None

def get_shelf(doc_number: str):
    for shelf_number, doc_numbers_on_shelf in directories.items():
        if doc_number in doc_numbers_on_shelf:
            return shelf_number
    return None

def main_program_loop():
    print("Добро пожаловать в программу!")
    print("Доступные команды:")
    print("'p' - узнать владельца документа по номеру")
    print("'s' - узнать полку, на которой хранится документ")
    print("'q' - выйти из программы")

    while True:
        command = input("Введите команду: ")

        if command == 'q':
            print("Программа завершена. До свидания!")
            break
        elif command == 'p':
            doc_num = input("Введите номер документа: ")
            owner = get_owner(doc_num)
            if owner:
                print(f"Результат: Владелец документа: {owner}")
            else:
                print("Результат: Документ с таким номером не найден.")
        elif command == 's':
            doc_num = input("Введите номер документа: ")
            shelf = get_shelf(doc_num)
            if shelf:
                print(f"Результат: Документ хранится на полке: {shelf}")
            else:
                print("Результат: Документ с таким номером не найден на полках.")
        else:
            print("Неизвестная команда. Пожалуйста, используйте 'p', 's' или 'q'.")

# Запуск основной программы
if __name__ == "__main__":
    main_program_loop()