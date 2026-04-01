import logging
import typing as t
from collections import defaultdict
from starlette.types import ASGIApp, Receive, Scope, Send
from connexion.exceptions import ProblemException
from connexion.lifecycle import ConnexionRequest
from connexion.middleware.abstract import RoutedAPI, RoutedMiddleware
from connexion.operations import AbstractOperation
from connexion.security import SecurityHandlerFactory
from connexion.spec import Specification
logger = logging.getLogger('connexion.middleware.security')

class SecurityOperation:

    def __init__(self, next_app: ASGIApp, *, security_handler_factory: SecurityHandlerFactory, security: list, security_schemes: dict):
        self.next_app = next_app
        self.security_handler_factory = security_handler_factory
        self.security = security
        self.security_schemes = security_schemes
        self.verification_fn = self._get_verification_fn()

    @classmethod
    def from_operation(cls, operation: t.Union[AbstractOperation, Specification], *, next_app: ASGIApp, security_handler_factory: SecurityHandlerFactory) -> 'SecurityOperation':
        """Create a SecurityOperation from an Operation of Specification instance

        :param operation: The operation can be both an Operation or Specification instance here
            since security is defined at both levels in the OpenAPI spec. Creating a
            SecurityOperation based on a Specification can be used to create a SecurityOperation
            for routes not explicitly defined in the specification.
        :param next_app: The next ASGI app to call.
        :param security_handler_factory: The factory to be used to generate security handlers for
            the different security schemes.
        """
        pass

    def _get_verification_fn(self):
        pass

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if not self.security:
            await self.next_app(scope, receive, send)
            return
        request = ConnexionRequest(scope)
        await self.verification_fn(request)
        await self.next_app(scope, receive, send)

class SecurityAPI(RoutedAPI[SecurityOperation]):

    def __init__(self, *args, auth_all_paths: bool=False, security_map: t.Optional[dict]=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.security_handler_factory = SecurityHandlerFactory(security_map)
        if auth_all_paths:
            self.add_auth_on_not_found()
        else:
            self.operations: t.MutableMapping[t.Optional[str], SecurityOperation] = {}
        self.add_paths()

    def add_auth_on_not_found(self) -> None:
        """Register a default SecurityOperation for routes that are not found."""
        pass

    def make_operation(self, operation: t.Union[AbstractOperation, Specification]) -> SecurityOperation:
        """Create a SecurityOperation from an Operation of Specification instance

        :param operation: The operation can be both an Operation or Specification instance here
            since security is defined at both levels in the OpenAPI spec. Creating a
            SecurityOperation based on a Specification can be used to create a SecurityOperation
            for routes not explicitly defined in the specification.
        """
        pass

class SecurityMiddleware(RoutedMiddleware[SecurityAPI]):
    """Middleware to check if operation is accessible on scope."""
    api_cls = SecurityAPI

class MissingSecurityOperation(ProblemException):
    pass