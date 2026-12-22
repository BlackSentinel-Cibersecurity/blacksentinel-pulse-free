"""Two-factor setup and passwords work with the installed packages."""

import base64

from app.core.security import hash_password, verify_password
from app.core.totp import totp_service


def test_qr_code_is_a_png():
    secret = totp_service.generate_secret()
    image = totp_service.generate_qr_code_base64(secret, "someone@example.com")
    head, data = image.split(",", 1)
    assert head == "data:image/png;base64"
    assert base64.b64decode(data).startswith(b"\x89PNG\r\n\x1a\n")
    assert totp_service.verify(secret, totp_service.get_current_token(secret))


def test_password_round_trip():
    hashed = hash_password("a long enough password")
    assert verify_password("a long enough password", hashed)
    assert not verify_password("another password", hashed)
