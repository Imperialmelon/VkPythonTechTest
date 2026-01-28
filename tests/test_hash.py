from app.utils.hash import hash, generate_salt


def test_hash_returns_hex_and_consistent():
    password = "my_secret_password"

    hashed1, salt1 = hash(password)

    assert isinstance(hashed1, str)
    assert isinstance(salt1, str)
    assert len(salt1) == 64
    assert len(hashed1) == 64

    hashed2, salt2 = hash(password, salt1)
    assert hashed1 == hashed2
    assert salt1 == salt2

    hashed3, _ = hash("other_password", salt1)
    assert hashed3 != hashed1
