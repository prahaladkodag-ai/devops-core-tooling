from dashboard import get_dashboard


def test_dashboard_with_deployments():
    result = get_dashboard("alice", ["d1", "d2"])
    assert result == {"user": "alice", "total": 2, "latest": "d2"}


def test_dashboard_empty_state():
    result = get_dashboard("bob", [])
    assert result == {"user": "bob", "total": 0, "latest": None}
