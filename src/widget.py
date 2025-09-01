from src.masks import get_mask_account, get_hidden_card

# Объявление функции

def mask_account_card(number_card) ->str :
    """Функция маскирует номер счета, номер карты"""
    """Visa Platinum 7000792289606361  # входной аргумент
       Visa Platinum 7000 79** **** 6361  # выход функции"""
    parts = number_card.split()

    number = parts[-1]
    if parts[0] == 'Счет':
        return 'Счет ' + get_hidden_card(number)

    return " ".join(parts[:-1]) + ' ' + get_mask_account(number)


cards = [
    'Maestro 1596837868705199',
    'Счет 64686473678894779589',
    'MasterCard 7158300734726758',
    'Счет 35383033474447895560',
    'Visa Classic 6831982476737658',
    'Visa Platinum 8990922113665229',
    'Visa Gold 5999414228426353',
    'Счет 73654108430135874305',
]

# Вызов функции
for card in cards:
    print(mask_account_card(card))




date1: str = "2024 - 03 - 11    T02: 26:18.671407"

def get_date (date1: str) ->str:
    """Функция преобразует дату по образцу"""

    date2: str = date1[12:14] + "." + date1[7:9] + "." + date1[:4]
    return date2
print(get_date(date1))

