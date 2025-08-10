from typing import Any


def get_mask_account(account: Any) -> str:
    """Функция маскирует номер счета"""
    return f"{account[:4]} {account[4:6]} ** **** {account[12:]}"  # выводит первые 6 цифр, и последние 4 цифры номера и делает пробел после каждой червертой цифры


print(get_mask_account("1234567812345678"))


def get_hidden_card(card: Any, number: Any = 2) -> str:
    """Функция маскирует номер карты"""
    return f"{'*' * number} {card.replace(' ', '')[-4:]}"  # выводит последние четыре цифры карты


print(get_hidden_card("1234567812345678"))
