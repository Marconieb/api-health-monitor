from dataclasses import asdict, dataclass
from time import perf_counter
from typing import Iterable
import requests

@dataclass
class CheckResult:
    url: str
    ok: bool
    status_code: int | None
    latency_ms: float | None
    error: str | None = None

def check_url(url: str, timeout: float = 5.0) -> CheckResult:
    start = perf_counter()
    try:
        response = requests.get(url, timeout=timeout, allow_redirects=True)
        elapsed = (perf_counter() - start) * 1000
        return CheckResult(url, response.ok, response.status_code, round(elapsed, 2))
    except requests.RequestException as exc:
        elapsed = (perf_counter() - start) * 1000
        return CheckResult(url, False, None, round(elapsed, 2), str(exc))

def check_many(urls: Iterable[str], timeout: float = 5.0):
    return [check_url(url, timeout) for url in urls]

def to_dict(result: CheckResult):
    return asdict(result)
