from app.core.security import get_password_hash, verify_password


def test_password_hash_roundtrip():
    hashed = get_password_hash("MySecurePass123")
    assert verify_password("MySecurePass123", hashed)
    assert not verify_password("badpass", hashed)
