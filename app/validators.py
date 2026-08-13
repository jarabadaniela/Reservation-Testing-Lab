from datetime import date, datetime, time, timedelta

from .exceptions import (
    InvalidCustomerNameError,
    InvalidServiceError,
    InvalidDurationError,
    InvalidReservationDateError,
    InvalidReservationTimeError,
)

ALLOWED_SERVICES = {"asesoria", "soporte", "demostracion"}
ALLOWED_DURATIONS = {30, 60}


def validate_customer_name(name: str) -> str:
    if not isinstance(name, str):
        raise InvalidCustomerNameError("El nombre debe ser texto.")
    normalized = name.strip()
    if len(normalized) < 3:
        raise InvalidCustomerNameError(
            "El nombre debe tener mínimo 3 caracteres."
        )
    return normalized


def validate_service(service: str) -> str:
    if not isinstance(service, str):
        raise InvalidServiceError("El servicio debe ser texto.")
    normalized = service.strip().lower()
    if normalized not in ALLOWED_SERVICES:
        raise InvalidServiceError("Servicio no permitido.")
    return normalized


def validate_duration(duration: int) -> int:
    if duration not in ALLOWED_DURATIONS:
        raise InvalidDurationError("La duración debe ser 30 o 60 minutos.")
    return duration


def validate_reservation_date(reservation_date: date, current_date: date) -> date:
    if reservation_date < current_date:
        raise InvalidReservationDateError(
            "No se permiten reservas para fechas anteriores a la fecha actual."
        )
    if reservation_date.weekday() >= 5:
        raise InvalidReservationDateError(
            "Solo se permiten reservas de lunes a viernes."
        )
    return reservation_date


def validate_reservation_time(
    reservation_time: time, duration: int
) -> time:
    start = datetime.combine(date.today(), reservation_time)
    opening = datetime.combine(date.today(), time(8, 0))
    ending = start + timedelta(minutes=duration)
    closing = datetime.combine(date.today(), time(17, 0))

    if start < opening:
        raise InvalidReservationTimeError(
            "La reserva no puede iniciar antes de las 08:00."
        )
    if ending > closing:
        raise InvalidReservationTimeError(
            "La reserva debe finalizar máximo a las 17:00."
        )
    return reservation_time
