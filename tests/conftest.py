import threading
import time

import pytest

from app.service import main


@pytest.fixture(scope="session", autouse=True)
def start_server():
    server_thread = threading.Thread(
        target=main,
        daemon=True
    )

    server_thread.start()

    time.sleep(1)

    yield