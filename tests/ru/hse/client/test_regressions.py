from unittest.mock import create_autospec

from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager


def test_zero_is_an_active_session():
    auth = create_autospec(IAuthorizationSource, instance=True)
    data = create_autospec(IAccountDataSource, instance=True)
    auth.register.return_value = OperationResponse(OperationResponse.SUCCEED, 0)
    auth.logout.return_value = OperationResponse(OperationResponse.SUCCEED)
    manager = AccountManager(auth, data)

    account = manager.register("alice", "fixture-password")

    assert account is not None
    assert account.active_session == 0
    assert manager.logout(account)
    auth.logout.assert_called_once_with("alice", 0)


def test_response_with_body_can_be_displayed():
    response = OperationResponse(OperationResponse.CONNECTION_ERROR, "offline")
    error = OperationException(response)

    assert str(error) == "No connection to server[offline]"
    assert error.to_result_string() == "11|1|offline"
