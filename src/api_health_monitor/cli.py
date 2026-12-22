import argparse
import json
from pathlib import Path
from .checks import check_many, to_dict

def main():
    parser = argparse.ArgumentParser(description="Check HTTP endpoint status and response time.")
    parser.add_argument("urls", nargs="*")
    parser.add_argument("--file", type=Path, help="One URL per line")
    parser.add_argument("--timeout", type=float, default=5.0)
    parser.add_argument("--json", dest="json_path", type=Path)
    args = parser.parse_args()
    urls = list(args.urls)
    if args.file:
        urls.extend(line.strip() for line in args.file.read_text().splitlines()
                    if line.strip() and not line.lstrip().startswith("#"))
    if not urls:
        parser.error("provide URLs or --file")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    results = check_many(urls, args.timeout)
    for result in results:
        code = str(result.status_code) if result.status_code is not None else "ERR"
        latency = f"{result.latency_ms:.2f} ms" if result.latency_ms is not None else "n/a"
        print(f"{'OK' if result.ok else 'FAIL':4} {code:>3} {latency:>12}  {result.url}")
    if args.json_path:
        args.json_path.write_text(json.dumps([to_dict(r) for r in results], indent=2) + "\n")
    raise SystemExit(0 if all(r.ok for r in results) else 1)
if __name__ == "__main__":
    main()
