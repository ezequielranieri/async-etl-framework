class DomainError(Exception):
    """Base class for domain exceptions."""


class ExtractionError(DomainError):
    """Raised when extraction fails."""


class TransformationError(DomainError):
    """Raised when transformation fails."""
