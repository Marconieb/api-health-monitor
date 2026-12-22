# api-health-monitor

A small CLI for checking HTTP endpoint availability and response latency.

## Features
- HTTP/HTTPS checks with configurable timeouts.
- Status codes and latency in milliseconds.
- Optional JSON report.
- Non-zero exit code if any endpoint fails (CI-friendly).

## Install
```bash
git clone https://github.com/Marconieb/api-health-monitor.git
cd api-health-monitor
python -m pip install -e .
```

## Usage
```bash
api-health-monitor https://example.com https://httpbin.org/status/204
api-health-monitor --file urls.txt --timeout 3 --json report.json
```
`urls.txt` contains one URL per line; lines beginning with `#` are ignored.

## Development
```bash
python -m pip install -e ".[test]"
python -m pytest
```

This is a one-shot checker, not a distributed uptime platform. It does not schedule recurring checks or send alerts. Only test endpoints you are authorized to access.

## Roadmap
Concurrent checks, history storage, recurring monitoring, and alert integrations.

## License
MIT. See [LICENSE](LICENSE).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and bug-report guidance.
