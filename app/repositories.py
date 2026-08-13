class InMemoryReservationRepository:
    def __init__(self):
        self._reservations = []

    def exists(self, reservation_date, reservation_time) -> bool:
        return any(
            item["date"] == reservation_date
            and item["time"] == reservation_time
            for item in self._reservations
        )

    def save(self, reservation: dict) -> dict:
        self._reservations.append(reservation)
        return reservation

    def list_all(self) -> list[dict]:
        return list(self._reservations)
