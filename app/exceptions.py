class DomainError(Exception):
    """Base exception for reservation domain errors."""


class InvalidCustomerNameError(DomainError):
    pass


class InvalidServiceError(DomainError):
    pass


class InvalidDurationError(DomainError):
    pass


class InvalidReservationDateError(DomainError):
    pass


class InvalidReservationTimeError(DomainError):
    pass


class DuplicateReservationError(DomainError):
    pass


   