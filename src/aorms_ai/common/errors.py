"""Explicit failures. Callers must not treat these as successful fallbacks."""


class AormsAIError(Exception):
    """Base error for this package."""


class ConfigError(AormsAIError):
    """A configuration file is missing or invalid."""


class DatasetLicenceError(AormsAIError):
    """A dataset licence does not allow the requested use."""


class DatasetValidationError(AormsAIError):
    """A training record failed validation."""


class GpuRequiredError(AormsAIError):
    """The requested training run cannot proceed on the current device."""


class ExportError(AormsAIError):
    """An artifact could not be exported."""


class InferenceError(AormsAIError):
    """Local inference failed."""


class CancelledError(InferenceError):
    """Inference was cancelled."""


class InferenceTimeoutError(InferenceError):
    """Inference exceeded its time limit."""


class AuthorisationError(AormsAIError):
    """A state-changing tool call was not authorised."""


class UnsupportedArchitectureError(AormsAIError):
    """The model architecture does not support the requested operation."""
