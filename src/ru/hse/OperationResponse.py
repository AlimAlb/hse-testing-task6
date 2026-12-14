import base64
import pickle  # nosec B403
from io import BytesIO
from typing import ClassVar

from javaobj import load


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: ClassVar["OperationResponse"]
    INCORRECT_SESSION_RESPONSE: ClassVar["OperationResponse"]
    CONNECTION_ERROR_RESPONSE: ClassVar["OperationResponse"]

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        return f"{self.code}|2|{self._response_to_string(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        try:
            if "|" not in string:
                code = int(string)
                if code >= 0:
                    return OperationResponse(code)
                return OperationResponse(cls.UNDEFINED_ERROR, string)

            raw_code, string_body = string.split("|", 1)
            code = int(raw_code)
            string = string_body
            raw_mode, body = string.split("|", 1)
            mode = int(raw_mode)
            if mode == 1:
                return OperationResponse(code, body)
            if mode == 2:
                return OperationResponse(code, cls._response_from_string(body))
            if mode == 3:
                return OperationResponse(code, cls.from_string(body))
        except (ValueError, RuntimeError):
            return OperationResponse(cls.UNDEFINED_ERROR, string)

        return OperationResponse(cls.UNDEFINED_ERROR, string)

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is not None:
            return f"{message}[{self.body}]"
        return message

    @staticmethod
    def _response_to_string(obj: object) -> str:
        # Keep the existing outbound encoding. Incoming data uses javaobj.load.
        try:
            serialized = pickle.dumps(obj)
            return base64.b64encode(serialized).decode("utf-8")
        except Exception as error:
            raise RuntimeError(f"Serialization error: {error}") from error

    @staticmethod
    def _response_from_string(string: str) -> object:
        try:
            data = base64.b64decode(string)
            java_obj = load(BytesIO(data))
            return java_obj.value
        except Exception as error:
            raise RuntimeError(f"Deserialization error: {error}") from error


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
