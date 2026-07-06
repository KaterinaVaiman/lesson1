from address import Address
from mailing import Mailing

to_address = Address(
    "101000",
    "Москва",
    "ул. Тверская",
    "10",
    "25"
)

from_address = Address(
    "190000",
    "Санкт-Петербург",
    "Невский проспект",
    "15",
    "8"
)

mail = Mailing(
    to_address,
    from_address,
    450,
    "RA123456789RU"
)

print(
    f"Отправление {mail.track} "
    f"из {mail.from_address.index}, {mail.from_address.city}, "
    f"{mail.from_address.street}, {mail.from_address.house} - "
    f"{mail.from_address.apartment} "
    f"в {mail.to_address.index}, {mail.to_address.city}, "
    f"{mail.to_address.street}, {mail.to_address.house} - "
    f"{mail.to_address.apartment}. "
    f"Стоимость {mail.cost} рублей."
)
