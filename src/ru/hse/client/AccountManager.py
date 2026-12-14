from collections import deque
from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ):
        self.server_auth_data: IAuthorizationSource | None = None
        self.server_accounts_data: IAccountDataSource | None = None
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def init(
        self,
        auth_source: IAuthorizationSource | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if self.server_auth_data is not None or self.server_accounts_data is not None:
            raise OperationException(
                OperationResponse(OperationResponse.ALREADY_INITIATED)
            )
        if auth_source is None or data_source is None:
            raise OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def register(self, login: str | None, password: str | None) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            self.register_exception(
                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
            )
            return None

        with self.accounts_lock:
            if login in self.active_accounts:
                self.register_exception(
                    OperationException(
                        OperationResponse(OperationResponse.ALREADY_INITIATED)
                    )
                )
                return None

            response = self.call_register(login, encoded)
            return self._finish_auth(
                login,
                response,
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.INCORRECT_RESPONSE,
                OperationResponse.ALREADY_LOGGED,
            )

    def login(self, login: str | None, password: str | None) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            self.register_exception(
                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
            )
            return None

        with self.accounts_lock:
            active_account = self.active_accounts.get(login)
            if active_account is not None:
                self.register_exception(
                    OperationException(
                        OperationResponse(
                            OperationResponse.ALREADY_LOGGED,
                            active_account.active_session,
                        )
                    )
                )
                return None

            response = self.call_login(login, encoded)
            return self._finish_auth(
                login,
                response,
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.NO_USER_INCORRECT_PASSWORD,
                OperationResponse.INCORRECT_RESPONSE,
                OperationResponse.ALREADY_LOGGED,
            )

    def _finish_auth(
        self, login: str, response: OperationResponse, *error_codes: int
    ) -> Account | None:
        account = response.body
        if response.code == OperationResponse.SUCCEED and isinstance(account, Account):
            self.active_accounts[login] = account
            return account

        self.register_exception(
            OperationException(self._checked_response(response, *error_codes))
        )
        return None

    def _account_response(
        self, login: str, response: OperationResponse, *error_codes: int
    ) -> OperationResponse:
        session = response.body
        if response.code == OperationResponse.SUCCEED and isinstance(session, int):
            account = Account(login)
            account.active_session = session
            account.init_data_storage(self.server_accounts_data)
            return OperationResponse(OperationResponse.SUCCEED, account)
        return self._checked_response(response, *error_codes)

    @staticmethod
    def _checked_response(
        response: OperationResponse, *accepted_codes: int
    ) -> OperationResponse:
        if response.code in accepted_codes:
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def call_register(self, login: str, password: str) -> OperationResponse:
        if self.server_auth_data is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        response = self.server_auth_data.register(login, password)
        return self._account_response(
            login,
            response,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.ALREADY_INITIATED,
        )

    def call_login(self, login: str, password: str) -> OperationResponse:
        if self.server_auth_data is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        response = self.server_auth_data.login(login, password)
        return self._account_response(
            login,
            response,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NO_USER_INCORRECT_PASSWORD,
            OperationResponse.ALREADY_LOGGED,
        )

    def call_logout(self, account: Account) -> OperationResponse:
        if self.server_auth_data is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        session = account.get_active_session()
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        response = self.server_auth_data.logout(account.get_login(), session)
        return self._checked_response(
            response,
            OperationResponse.SUCCEED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NOT_LOGGED,
            OperationResponse.INCORRECT_SESSION,
        )

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            self.register_exception(
                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
            )
            return False

        login = account.get_login()
        with self.accounts_lock:
            active_account = self.active_accounts.get(login)
            if active_account is None:
                self.register_exception(
                    OperationException(OperationResponse.NOT_LOGGED_RESPONSE)
                )
                return False
            response = self.call_logout(active_account)
            if response.code == OperationResponse.SUCCEED:
                del self.active_accounts[login]
                return True

            error = self._checked_response(
                response,
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.NOT_LOGGED,
                OperationResponse.INCORRECT_SESSION,
                OperationResponse.INCORRECT_RESPONSE,
            )
            self.register_exception(OperationException(error))
            return False

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
