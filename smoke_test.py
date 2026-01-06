import sys
import urllib.request


def check(path, expected):
    url = f'http://127.0.0.1:5000{path}'
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            status = r.getcode()
            body = r.read().decode('utf-8', errors='ignore')
    except Exception as e:
        print(f'ERROR accessing {url}: {e}')
        return False
    if status != 200:
        print(f'BAD STATUS {status} for {url}')
        return False
    if expected not in body:
        print(f'EXPECTED text "{expected}" not found on {url}')
        return False
    print(f'OK: {path} -> {status}')
    return True


def main():
    checks = [('/', 'Login'), ('/vender', 'Vender'), ('/arqueo', 'Arqueo'), ('/admin', 'Admin')]
    all_ok = True
    for path, expected in checks:
        if not check(path, expected):
            all_ok = False
    if all_ok:
        print('SMOKE TEST PASSED')
        return 0
    else:
        print('SMOKE TEST FAILED')
        return 2


if __name__ == '__main__':
    sys.exit(main())
