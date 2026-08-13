from datetime import date, time

import pytest

from app.exceptions import (
    DuplicateReservationError,
    InvalidDurationError,
    InvalidServiceError,
)
from app.reservation_service import ReservationService


def test_valid_reservation_is_created_with_confirmed_status(
    service, repository, current_date, valid_reservation_data
):
    result = service.create(valid_reservation_data, current_date)

    assert result["status"] == "confirmed"
    assert repository.list_all() == [result]


def test_confirmation_code_comes_from_injected_dependency(
    service, current_date, valid_reservation_data
):
    result = service.create(valid_reservation_data, current_date)

    assert result["confirmation_code"] == "CONF-001"


def test_name_and_service_are_normalized(
    service, current_date, valid_reservation_data
):
    data = {**valid_reservation_data, "customer_name": "  Ana Perez  ", "service": " SOPORTE "}
    result = service.create(data, current_date)

    assert result["customer_name"] == "Ana Perez"
    assert result["service"] == "soporte"


def test_valid_reservation_is_stored(
    service, repository, current_date, valid_reservation_data
):
    service.create(valid_reservation_data, current_date)

    assert len(repository.list_all()) == 1


def test_duplicate_reservation_is_rejected(
    service, current_date, valid_reservation_data
):
    service.create(valid_reservation_data, current_date)

    with pytest.raises(DuplicateReservationError):
        service.create(valid_reservation_data, current_date)


@pytest.mark.parametrize(
    ("field", "value", "exception"),
    [
        ("service", "otro", InvalidServiceError),
        ("duration", 45, InvalidDurationError),
    ],
)
def test_invalid_data_is_rejected_without_persistence(
    service, repository, current_date, valid_reservation_data,
    field, value, exception
):
    data = {**valid_reservation_data, field: value}

    with pytest.raises(exception):
        service.create(data, current_date)

    assert repository.list_all() == []


def test_repository_starts_empty_for_each_test(repository):
    assert repository.list_all() == []


def test_repository_instances_are_independent():
    from app.repositories import InMemoryReservationRepository

    first = InMemoryReservationRepository()
    second = InMemoryReservationRepository()

    first.save({"date": date(2026, 8, 14), "time": time(10, 0)})

    assert len(first.list_all()) == 1
    assert second.list_all() == []
