from datetime import date, time
from decimal import Decimal


class Visit:
    def __init__(
        self,
        cat_name: str,
        cat_breed: str,
        cat_weight: Decimal,
        is_aggressive: bool,
        services: str,
        service_date: date,
        service_time: time,
    ) -> None:

        self.cat_name = cat_name
        self.cat_breed = cat_breed
        self.cat_weight = cat_weight
        self.is_aggressive = bool(is_aggressive)
        self.services = services
        self.service_date = service_date
        self.service_time = service_time
        self._status = "planned"

    @property
    def cat_name(self) -> str:
        return self._cat_name

    @cat_name.setter
    def cat_name(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned or any(ch.isdigit() for ch in cleaned):
            raise ValueError("!!! Incorrect cat name value is set !!!")
        self._cat_name = cleaned



    @property
    def cat_weight(self) -> Decimal:
        return self._cat_weight

    @cat_weight.setter
    def cat_weight(self, value: Decimal) -> None:
        if not (1 <= value <= 20):
            raise ValueError("!!! Incorrect cat weight value is set (1-20 kg) !!!")
        self._cat_weight = value



    @property
    def services(self) -> str:
        return self._services

    @services.setter
    def services(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("!!! Services list cannot be empty !!!")
        self._services = cleaned



    @property
    def status(self) -> str:
        return self._status

    def check_expiration(self) -> str:
        if self.service_date < date.today():
            self._status = "expired"
        else:
            self._status = "planned"
        return self._status


    