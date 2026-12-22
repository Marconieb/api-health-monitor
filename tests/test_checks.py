import requests
from api_health_monitor.checks import check_url

class Response:
    ok = True
    status_code = 204

def test_success(monkeypatch):
    monkeypatch.setattr("api_health_monitor.checks.requests.get", lambda *a, **k: Response())
    result = check_url("https://example.com")
    assert result.ok and result.status_code == 204

def test_timeout(monkeypatch):
    def fail(*args, **kwargs):
        raise requests.Timeout("timed out")
    monkeypatch.setattr("api_health_monitor.checks.requests.get", fail)
    result = check_url("https://example.com")
    assert not result.ok and "timed out" in result.error
