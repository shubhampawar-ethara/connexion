"""
Validation Middleware.
"""
import logging
import typing as t
from starlette.types import ASGIApp, Receive, Scope, Send
from connexion import utils
from connexion.datastructures import MediaTypeDict
from connexion.exceptions import NonConformingResponseHeaders
from connexion.middleware.abstract import RoutedAPI, RoutedMiddleware
from connexion.operations import AbstractOperation
from connexion.validators import VALIDATOR_MAP
logger = logging.getLogger('connexion.middleware.validation')

class ResponseValidationOperation:

    def __init__(self, next_app: ASGIApp, *, operation: AbstractOperation, validator_map: t.Optional[dict]=None) -> None:
        self.next_app = next_app
        self._operation = operation
        self._validator_map = VALIDATOR_MAP.copy()
        self._validator_map.update(validator_map or {})

    def extract_content_type(self, headers: t.List[t.Tuple[bytes, bytes]]) -> t.Tuple[str, str]:
        """Extract the mime type and encoding from the content type headers.

        :param headers: Headers from ASGI scope

        :return: A tuple of mime type, encoding
        """
        pass

    def validate_mime_type(self, mime_type: str) -> None:
        """Validate the mime type against the spec if it defines which mime types are produced.

        :param mime_type: mime type from content type header
        """
        pass

    @staticmethod
    def validate_required_headers(headers: t.List[tuple], response_definition: dict) -> None:
        pass

    async def __call__(self, scope: Scope, receive: Receive, send: Send):

        async def wrapped_send(message: t.MutableMapping[str, t.Any]) -> None:
            nonlocal send
            if message['type'] == 'http.response.start':
                headers = message['headers']
                mime_type, encoding = self.extract_content_type(headers)
                if message['status'] < 400:
                    self.validate_mime_type(mime_type)
                status = str(message['status'])
                response_definition = self._operation.response_definition(status, mime_type)
                self.validate_required_headers(headers, response_definition)
                try:
                    body_validator = self._validator_map['response'][mime_type]
                except KeyError:
                    logger.info(f'Skipping validation. No validator registered for content type: {mime_type}.')
                else:
                    validator = body_validator(scope, schema=self._operation.response_schema(status, mime_type), nullable=utils.is_nullable(self._operation.response_definition(status, mime_type)), encoding=encoding)
                    send = validator.wrap_send(send)
            return await send(message)
        await self.next_app(scope, receive, wrapped_send)

class ResponseValidationAPI(RoutedAPI[ResponseValidationOperation]):
    """Validation API."""

    def __init__(self, *args, validator_map=None, validate_responses=False, **kwargs):
        super().__init__(*args, **kwargs)
        self.validator_map = validator_map
        self.validate_responses = validate_responses
        self.add_paths()

    def make_operation(self, operation: AbstractOperation) -> ResponseValidationOperation:
        pass

class ResponseValidationMiddleware(RoutedMiddleware[ResponseValidationAPI]):
    """Middleware for validating requests according to the API contract."""
    api_cls = ResponseValidationAPI