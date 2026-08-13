from datetime import date, time

import pytest

from app.exceptions import (
    InvalidCustomerNameError,
    InvalidServiceError,
    InvalidDurationError,
    InvalidReservationDateError,
    InvalidReservationTimeError,
)
from app.validators import (
    validate_customer_name,
    validate_service,
    validate_duration,
    validate_reservation_date,
    validate_reservation_time,
)


def test_customer_name_is_normalized():
    assert validate_customer_name("  Daniela  ") == "Daniela"


@pytest.mark.parametrize("name", ["", "A", "  AB  "])
def test_customer_name_rejects_too_short_values(name):
    with pytest.raises(InvalidCustomerNameError):
        validate_customer_name(name)


@pytest.mark.parametrize(
    ("service", "expected"),
    [
        ("asesoria", "asesoria"),
        ("  SOPORTE ", "soporte"),
        ("Demostracion", "demostracion"),
    ],
)
def test_service_normalizes_valid_values(service, expected):
    assert validate_service(service) == expected


def test_service_rejects_unknown_value():
    with pytest.raises(InvalidServiceError):
        validate_service("consultoria")


@pytest.mark.parametrize("duration", [30, 60])
def test_duration_accepts_allowed_values(duration):
    assert validate_duration(duration) == duration


@pytest.mark.parametrize("duration", [0, 15, 90])
def test_duration_rejects_invalid_values(duration):
    with pytest.raises(InvalidDurationError):
        validate_duration(duration)


def test_reservation_date_accepts_weekday(current_date):
    valid_date = date(2026, 8, 14)
    assert validate_reservation_date(valid_date, current_date) == valid_date


def test_reservation_date_rejects_past_date(current_date):
    with pytest.raises(InvalidReservationDateError):
        validate_reservation_date(date(2026, 8, 12), current_date)


@pytest.mark.parametrize(
    "weekend",
    [date(2026, 8, 15), date(2026, 8, 16)],
)
def test_reservation_date_rejects_weekends(current_date, weekend):
    with pytest.raises(InvalidReservationDateError):
        validate_reservation_date(weekend, current_date)


def test_reservation_time_accepts_opening_time():
    assert validate_reservation_time(time(8, 0), 30) == time(8, 0)


def test_reservation_time_accepts_last_valid_block():
    assert validate_reservation_time(time(16, 0), 60) == time(16, 0)


def test_reservation_time_rejects_before_opening():
    with pytest.raises(InvalidReservationTimeError):
        validate_reservation_time(time(7, 59), 30)


def test_reservation_time_rejects_finishing_after_17():
    with pytest.raises(InvalidReservationTimeError):
        validate_reservation_time(time(16, 30), 60)
