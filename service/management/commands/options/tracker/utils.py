import json
from datetime import datetime


def open_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)  # метод load считывает файл


def get_transactions(transactions_data):
    executed_transactions = [i for i in transactions_data if
                             i.get('state') == 'EXECUTED' and i.get('from')]  # генератор списка
    sorted_transactions = sorted(executed_transactions, key=lambda x: x['date'], reverse=True)  # сортировка по дате
    return sorted_transactions[:5]


def get_timetrue(date):
    datetime_object = datetime.strptime(date, "%Y-%m-%dT%H:%M:%S.%f")
    formatted_date = datetime_object.strftime("%d.%m.%Y")
    return formatted_date


def mask_card(from_info):
    from_info = from_info.split()
    number = from_info.pop()
    first_numbers = number[:6]
    last_numbers = number[-4:]
    a = f"{first_numbers}******{last_numbers}"
    return f'{" ".join(from_info)} {" ".join([a[i:i + 4] for i in range(0, len(a), 4)])}'


def mask_account(to_info):
    to_info = to_info.split()
    number = to_info.pop()
    return f'{" ".join(to_info)} **{number[-4:]}'


def summa_perevoda(summa, currency):
    return f"{summa} {currency['name']}"


def correct_output(row):
    return (f'{get_timetrue(row["date"])} {row["description"]}\n' 
            f'{mask_card(row["from"])} -> {mask_account(row["to"])}\n'
            f'{summa_perevoda(row["operationAmount"]["amount"], row["operationAmount"]["currency"])}\n')

