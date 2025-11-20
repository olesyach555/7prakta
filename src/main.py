import json
import os
from datetime import datetime

DATA_FILE = "finance_data.json"
data = []

def load_data():
    """Загружает данные из файла."""
    global data
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []

def save_data():
    """Сохраняет данные в файл."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def add_operation():
    """Добавляет новую операцию (доход или расход)."""
    op_type = input("Введите тип операции (доход/расход): ").lower()
    if op_type not in ["доход", "расход"]:
        print("Неверный тип операции.")
        return

    try:
        amount = float(input("Введите сумму: "))
    except ValueError:
        print("Сумма должна быть числом.")
        return

    category = input("Введите категорию: ")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    operation = {
        "дата": date,
        "тип": op_type,
        "сумма": amount,
        "категория": category
    }

    data.append(operation)
    print("Операция успешно добавлена.")

def view_operations():
    """Выводит список всех операций."""
    if not data:
        print("Операций пока нет.")
        return

    for op in data:
        print(f"Дата: {op['дата']}, Тип: {op['тип']}, Сумма: {op['сумма']}, Категория: {op['категория']}")

def show_balance():
    """Рассчитывает и выводит текущий баланс."""
    total_income = sum(op['сумма'] for op in data if op['тип'] == 'доход')
    total_expense = sum(op['сумма'] for op in data if op['тип'] == 'расход')
    balance = total_income - total_expense

    print(f"Общий доход: {total_income}")
    print(f"Общий расход: {total_expense}")
    print(f"Текущий баланс: {balance}")

def main():
    load_data()
    while True:
        print("\nМеню:")
        print("1. Добавить операцию")
        print("2. Показать все операции")
        print("3. Показать баланс")
        print("4. Выход")

        choice = input("Выберите действие: ")

        if choice == '1':
            add_operation()
        elif choice == '2':
            view_operations()
        elif choice == '3':
            show_balance()
        elif choice == '4':
            save_data()
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод. Пожалуйста, выберите пункт из меню.")

if __name__ == "__main__":
    main()
