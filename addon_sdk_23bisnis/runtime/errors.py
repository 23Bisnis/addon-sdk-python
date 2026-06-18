"""Exception taxonomy for inbound-request verification failures."""


class AddonVerificationError(Exception):
    """Base class for all verification failures."""


class SignatureError(AddonVerificationError):
    def __init__(self, message: str = "invalid signature") -> None:
        super().__init__(message)


class SkewError(AddonVerificationError):
    def __init__(self, message: str = "timestamp skew exceeded") -> None:
        super().__init__(message)


class ReplayError(AddonVerificationError):
    def __init__(self, message: str = "nonce replay detected") -> None:
        super().__init__(message)


class ExpiredError(AddonVerificationError):
    def __init__(self, message: str = "token expired") -> None:
        super().__init__(message)


class AudienceError(AddonVerificationError):
    def __init__(self, message: str = "audience mismatch") -> None:
        super().__init__(message)
