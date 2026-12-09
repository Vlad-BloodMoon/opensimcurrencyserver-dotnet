#!/usr/bin/env python3
"""Read-only safety smoke test for viewer currency purchase denial.

Default target: MoneyServer_TEST at 127.0.0.1:8018. No valid avatar or
session is supplied, so any successful response is an authorization failure.
Requires only Python 3 standard library.
"""
import argparse
import sys
import urllib.request
import xmlrpc.client

def request(url, method, amount=1):
    payload = {
        "agentId": "00000000-0000-0000-0000-000000000001",
        "secureSessionId": "00000000-0000-0000-0000-000000000002",
        "currencyBuy": amount,
        "confirm": "not-a-valid-confirmation",
    }
    body = xmlrpc.client.dumps((payload,), methodname=method).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "text/xml"})
    try:
        with urllib.request.urlopen(req, timeout=8) as response:
            data = response.read()
    except urllib.error.HTTPError as error:
        if error.code == 403:
            return False, "HTTP 403 denied"
        raise
    parsed, _ = xmlrpc.client.loads(data)
    if not parsed or not isinstance(parsed[0], dict):
        raise RuntimeError("Unexpected XML-RPC response")
    return parsed[0].get("success", None) is True, str(parsed[0])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://127.0.0.1:8018",
                        help="Test server ONLY; do not point at live systems")
    args = parser.parse_args()
    base = args.base_url.rstrip("/")
    for endpoint in ("/currency.php", "/"):
        for method in ("getCurrencyQuote", "buyCurrency"):
            url = base + endpoint
            try:
                allowed, detail = request(url, method)
            except Exception as e:
                print(f"ERROR {endpoint} {method}: {e}")
                return 2
            print(f"{endpoint} {method}: {'INSECURE SUCCESS' if allowed else 'denied'}: {detail}")
            if allowed:
                print("STOP: unauthorized viewer purchase request was accepted")
                return 1
    print("PASS: missing/invalid viewer credentials cannot obtain currency")
    return 0

if __name__ == "__main__":
    sys.exit(main())
