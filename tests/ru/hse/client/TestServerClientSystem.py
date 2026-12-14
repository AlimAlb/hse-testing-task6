import os
import socket
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(server, log_path, timeout=12):
    deadline = time.monotonic() + timeout
    while server.poll() is None and time.monotonic() < deadline:
        if "Enter stop to stop a server:" in log_path.read_text(
            encoding="utf-8", errors="replace"
        ):
            return
        time.sleep(0.1)

    log = log_path.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Java server did not become ready:\n{log}")


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    jar_path = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    host = "127.0.0.1"
    with socket.socket() as listener:
        listener.bind((host, 0))
        port = listener.getsockname()[1]

    run_dir = tmp_path_factory.mktemp("account-server")
    log_path = run_dir / "server.log"
    with log_path.open("wb") as log:
        process = Popen(
            ["java", "-jar", str(jar_path), str(port)],
            cwd=run_dir,
            stdin=PIPE,
            stdout=log,
            stderr=STDOUT,
        )
        try:
            _wait_for_server(process, log_path)
            yield f"http://{host}:{port}"
        finally:
            try:
                process.communicate(input=b"stop\n", timeout=5)
            except TimeoutExpired:
                process.kill()
                process.wait()


class TestServerClientSystem:
    def test_client_register_success(self, server_url):
        client = Client(server_url, None)
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, server_url):
        client = Client(server_url, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert account is not None
        assert client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_changes_balance(self, server_url):
        client = Client(server_url, None)
        account = client.register(f"balance_{uuid4().hex}", "somePassword")
        assert account is not None

        start = client.get_balance(account)
        assert client.deposit(account, 12.5) == pytest.approx(start + 12.5)
        assert client.withdraw(account, 5.0) == pytest.approx(start + 7.5)
        assert client.get_balance(account) == pytest.approx(start + 7.5)
        assert client.logout(account)
