from datetime import date, time
from decimal import Decimal, InvalidOperation
from typing import Any

from lab6.abc_methods import Reader, Writer
from lab6.Visit_obj import Visit


class Validation:
    def __init__(self, reader: Reader, json_writer: Writer, sql_writer: Writer, log_file: str) -> None:
        self.reader = reader
        self.json_writer = json_writer
        self.sql_writer = sql_writer
        self.log_file = log_file

    def process(self) -> None:
        raw_data = self.reader.read_data()
        planned_visits: list[dict[str, Any]] = []
        expired_visits: list[dict[str, Any]] = []

        with open(self.log_file, "w", encoding="utf-8") as error_log:
            for row in raw_data:
                try:
                    visit = Visit(
                        cat_name=row["cat_name"],
                        cat_breed=row["cat_breed"],
                        cat_weight=Decimal(row["cat_weight"]),
                        is_aggressive=row["is_aggressive"].lower() == "true",
                        services=row["services"],
                        service_date=date.fromisoformat(row["service_date"]),
                        service_time=time.fromisoformat(row["service_time"]),
                    )

                    visit.check_expiration()
                    visit_dict = {
                        "cat_name": visit.cat_name,
                        "cat_breed": visit.cat_breed,
                        "cat_weight": float(visit.cat_weight),
                        "is_aggressive": visit.is_aggressive,
                        "services": visit.services,
                        "service_date": visit.service_date.isoformat(),
                        "service_time": visit.service_time.strftime("%H:%M"),
                        "status": visit.status,
                    }

                    if visit.status == "expired":
                        expired_visits.append(visit_dict)
                    else:
                        planned_visits.append(visit_dict)

                except (ValueError, InvalidOperation) as error:
                    error_msg = f"Mistake in {row['cat_name']}: {error}"
                    print(error_msg)
                    error_log.write(error_msg + "\n")

        self.json_writer.write_data(planned_visits)
        self.sql_writer.write_data(expired_visits)
        print(f"\nDone! Planned (JSON): {len(planned_visits)} | Expired (PostgreSQL): {len(expired_visits)}")