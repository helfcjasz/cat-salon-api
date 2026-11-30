from typing import Any

from lab4.db import get_connection
from lab6.abc_methods import Reader, Writer

class SQLWriter(Writer):

    def write_data(self, data: list[dict[str, Any]])-> None:
        with get_connection() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS expired_visits(
                    id SERIAL PRIMARY KEY,
                    cat_name TEXT NOT NULL,
                    cat_breed TEXT NOT NULL,
                    cat_weight NUMERIC(5, 2) NOT NULL,
                    is_aggressive BOOLEAN NOT NULL,
                    services TEXT NOT NULL,
                    service_date DATE NOT NULL,
                    service_time TIME NOT NULL,
                    status TEXT NOT NULL

                )
                """
            )

            conn.execute("DELETE FROM expired_visits")

            for row in data:
                conn.execute(
                    """
                    INSERT INTO expired_visits (
                        cat_name, cat_breed, cat_weight, is_aggressive,
                        services, service_date, service_time, status
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        row["cat_name"],
                        row["cat_breed"],
                        row["cat_weight"],
                        row["is_aggressive"],
                        row["services"],
                        row["service_date"],
                        row["service_time"],
                        row["status"],
                    ),

                )





class SQLReader(Reader):
    
    def read_data(self) -> list[dict[str, Any]]:
        with get_connection() as conn:
            cursor = conn.execute("SELECT * FROM expired_visits ORDER BY id")
            columns = [desc[0] for desc in cursor.description] if cursor.description else []
            return [dict(zip(columns, row)) for row in cursor.fetchall()]