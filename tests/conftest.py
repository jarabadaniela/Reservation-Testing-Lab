import pytest
from datetime import date, time

from app.repositories import InMemoryReservationRepository
from app.reservation_service import ReservationService


@pytest.fixture
def current_date():
    return date(2026, 8, 13)  # jueves


@pytest.fixture
def valid_reservation_data():
    return {
        "customer_name": "Daniela Jaraba",
        "service": "asesoria",
        "duration": 60,
        "date": date(2026, 8, 14),  # viernes
        "time": time(10, 0),
    }


@pytest.fixture
def repository():
    return InMemoryReservationRepository()


@pytest.fixture
def confirmation_generator():
    return lambda: "CONF-001"


@pytest.fixture
def service(repository, confirmation_generator):
    return ReservationService(repository, confirmation_generator)
