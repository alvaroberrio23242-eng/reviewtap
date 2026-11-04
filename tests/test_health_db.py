from unittest.mock import patch

from app.extensions import db


def test_health_toca_la_base(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "healthy"


def test_health_503_si_la_base_falla(client):
    with patch.object(db.session, "execute", side_effect=Exception("boom")):
        r = client.get("/health")
    assert r.status_code == 503
    assert r.get_json()["status"] == "unhealthy"