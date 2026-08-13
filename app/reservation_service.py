from .exceptions import DuplicateReservationError
from .validators import (
    validate_customer_name,
    validate_service,
    validate_duration,
    validate_reservation_date,
    validate_reservation_time,
)


class ReservationService:
    def __init__(self, repository, confirmation_code_generator):
        self.repository = repository
        self.confirmation_code_generator = confirmation_code_generator

    def create(self, data: dict, current_date):
        customer_name = validate_customer_name(data["customer_name"])
        service = validate_service(data["service"])
        duration = validate_duration(data["duration"])
        reservation_date = validate_reservation_date(
            data["date"], current_date
        )
        reservation_time = validate_reservation_time(
            data["time"], duration
        )

        if self.repository.exists(reservation_date, reservation_time):
            raise DuplicateReservationError(
                "Ya existe una reserva para la misma fecha y hora."
            )

        reservation = {
            "customer_name": customer_name,
            "service": service,
            "duration": duration,
            "date": reservation_date,
            "time": reservation_time,
            "status": "confirmed",
            "confirmation_code": self.confirmation_code_generator(),
        }

        return self.repository.save(reservation)
