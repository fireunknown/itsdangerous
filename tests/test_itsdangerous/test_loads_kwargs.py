import pytest

from itsdangerous.serializer import Serializer
from itsdangerous.url_safe import URLSafeSerializer


def test_url_safe_serializer_loads_rejects_max_age():
    serializer = URLSafeSerializer("secret")
    signed = serializer.dumps("value")

    with pytest.raises(TypeError):
        serializer.loads(signed, max_age=-1)


def test_serializer_loads_rejects_unknown_keyword():
    serializer = Serializer("secret")
    signed = serializer.dumps({"id": 42})

    with pytest.raises(TypeError):
        serializer.loads(signed, unknown_keyword=True)
