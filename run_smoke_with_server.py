import time
import sys
from threading import Thread

import app
import smoke_test


def run_server():
    # disable reloader to avoid double-starting
    app.app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False)


def main():
    t = Thread(target=run_server, daemon=True)
    t.start()
    time.sleep(1)
    rc = smoke_test.main()
    # allow server thread to exit with process
    return rc


if __name__ == '__main__':
    sys.exit(main())
