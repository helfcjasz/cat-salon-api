import json
import requests
from langchain_core.tools import tool
from pathlib import Path
from typing import Literal


API_URL = "http://127.0.0.1:8000/api/items"
WORK_HOURS = ["10:00", "11:00", "12:00", "13:00", "14:00", "15:00"]
MEMORY_FILE = Path(__file__).parent / "memory.json"

ALLOWED_SERVICES = (
    "Вичісування",
    "Купання та сушіння",
    "Догляд за кігтиками та вушками",
    "Гігієнічна стрижка",
    "Масаж лапок"
)

ServiceType = Literal[
    "Вичісування",
    "Купання та сушіння",
    "Догляд за кігтиками та вушками",
    "Гігієнічна стрижка",
    "Масаж лапок"
]


def get_all_visits() -> list[dict]:
    responce = requests.get(API_URL, timeout=5)
    responce.raise_for_status()
    return responce.json()



@tool
def get_filtered_visits(date: str) -> str:
    """Повертає записи та вільні години на вказану дату (YYYY-MM-DD)."""
    visits = [visit for visit in get_all_visits() if visit.get("serviceDate") == date]
    busy = {visit.get("serviceTime", "")[:5] for visit in visits}
    free = [hour for hour in WORK_HOURS if hour not in busy]
    return json.dumps({"visits": visits, "free_hours": free}, ensure_ascii=False)




@tool
def create_visit(cat_name: str, cat_breed: str, cat_weight: float, is_aggressive: bool, service_type: ServiceType, service_date: str, service_time: str) -> str:
    """Створює новий візит через POST /api/items.
    service_type має бути ТІЛЬКИ однією з українських назв:
    'Вичісування', 'Купання та сушіння', 'Догляд за кігтиками та вушками', 'Гігієнічна стрижка'.
    """
    payload = {
        "catName": cat_name,
        "catBreed": cat_breed,
        "serviceType": service_type,
        "serviceDate": service_date,
        "serviceTime": service_time,
        "catMass": cat_weight,
        "agr_confirmation": is_aggressive
    }

    if service_type not in ALLOWED_SERVICES:
        return (
            f"Помилка: невідома послуга '{service_type}'. "
            f"Дозволені: {', '.join(ALLOWED_SERVICES)}."
        )

    responce = requests.post(API_URL, json=payload, timeout=5)
    if not responce.ok:
        print(f"\n[DEBUG 422] payload={payload}")
        print(f"[DEBUG 422] body={responce.text}\n")
        return f"Помилка API ({responce.status_code}): {responce.text}"


@tool
def delete_visit(visit_id: int) -> str:
    """Видаляє візит за його ID через DELETE /api/items/{id}."""
    responce = requests.delete(f"{API_URL}/{visit_id}", timeout=5)
    responce.raise_for_status()
    return (f"візит #{visit_id} видалено")


@tool
def cat_memory(cat_name: str, note: str = "") -> str:
    """Читає або зберігає нотатку про кота в memory.json. Якщо note порожній — читає, інакше — зберігає."""
    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, encoding="utf-8") as file:
            data = json.load(file)
    else:
        data = {}

    key = cat_name.lower()
    if note:
        data[key] = note
        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        return f"Нотатку для {cat_name} збережено."
    return data.get(key, f"Нотаток для {cat_name} немає.")


@tool
def get_all_notes() -> str:
    """Повертає всі збережені нотатки про котів із memory.json."""
    if not MEMORY_FILE.exists():
        return "Збережених нотаток немає."
    with open(MEMORY_FILE, encoding="utf-8") as file:
        data = json.load(file)
    if not data:
        return "Збережених нотаток немає."
    return json.dumps(data, ensure_ascii=False)


@tool
def get_cat_visits(cat_name: str) -> str:
    """Повертає всі візити конкретного кота за його ім'ям."""
    target = cat_name.strip().lower()
    visits = [
        visit for visit in get_all_visits()
        if visit.get("catName", "").strip().lower() == target
    ]
    if not visits:
        return f"Візитів для кота '{cat_name}' не знайдено."
    return json.dumps(visits, ensure_ascii=False)

ALL_TOOLS = [get_filtered_visits, create_visit, delete_visit, cat_memory, get_all_notes, get_cat_visits]