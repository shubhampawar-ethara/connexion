import json
import logging
import re
import typing as t
from contextvars import ContextVar
from starlette.requests import Request as StarletteRequest
from starlette.responses import RedirectResponse
from starlette.responses import Response as StarletteResponse
from starlette.routing import Router
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates
from starlette.types import ASGIApp, Receive, Scope, Send
from connexion.jsonifier import Jsonifier
from connexion.middleware import SpecMiddleware
from connexion.middleware.abstract import AbstractSpecAPI
from connexion.options import SwaggerUIConfig, SwaggerUIOptions
from connexion.spec import Specification
from connexion.utils import yamldumper
logger = logging.getLogger('connexion.middleware.swagger_ui')
_original_scope: ContextVar[Scope] = ContextVar('SCOPE')

class SwaggerUIAPI(AbstractSpecAPI):

    def __init__(self, *args, default: ASGIApp, swagger_ui_options: t.Optional[SwaggerUIOptions]=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.router = Router(default=default)
        self.options = SwaggerUIConfig(swagger_ui_options, oas_version=self.specification.version)
        if self.options.openapi_spec_available:
            self.add_openapi_json()
            self.add_openapi_yaml()
        if self.options.swagger_ui_available:
            self.add_swagger_ui()
        self._templates = Jinja2Templates(directory=str(self.options.swagger_ui_template_dir))

    @staticmethod
    def normalize_string(string):
        pass

    def _base_path_for_prefix(self, request: StarletteRequest) -> str:
        """
        returns a modified basePath which includes the incoming root_path.
        """
        pass

    def _spec_for_prefix(self, request) -> dict:
        """
        returns a spec with a modified basePath / servers block
        which corresponds to the incoming request path.
        This is needed when behind a path-altering reverse proxy.
        """
        pass

    def add_openapi_json(self):
        """
        Adds openapi json to {base_path}/openapi.json
             (or {base_path}/swagger.json for swagger2)
        """
        pass

    def add_openapi_yaml(self):
        """
        Adds openapi json to {base_path}/openapi.json
             (or {base_path}/swagger.json for swagger2)
        """
        pass

    async def _get_openapi_json(self, request):
        pass

    async def _get_openapi_yaml(self, request):
        pass

    def add_swagger_ui(self):
        """
        Adds swagger ui to {base_path}/ui/
        """
        pass

    async def _get_swagger_ui_home(self, req):
        pass

    async def _get_swagger_ui_config(self, request):
        pass

class SwaggerUIMiddleware(SpecMiddleware):

    def __init__(self, app: ASGIApp) -> None:
        """Middleware that hosts a swagger UI.

        :param app: app to wrap in middleware.
        """
        self.app = app
        self.router = Router(default=self.default_fn)

    def add_api(self, specification: Specification, base_path: t.Optional[str]=None, arguments: t.Optional[dict]=None, **kwargs) -> None:
        """Add an API to the router based on a OpenAPI spec.

        :param specification: OpenAPI spec.
        :param base_path: Base path where to add this API.
        :param arguments: Jinja arguments to replace in the spec.
        """
        pass

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope['type'] != 'http':
            await self.app(scope, receive, send)
            return
        _original_scope.set(scope.copy())
        await self.router(scope, receive, send)

    async def default_fn(self, _scope: Scope, receive: Receive, send: Send) -> None:
        """
        Callback to call next app as default when no matching route is found.

        Unfortunately we cannot just pass the next app as default, since the router manipulates
        the scope when descending into mounts, losing information about the base path. Therefore,
        we use the original scope instead.

        This is caused by https://github.com/encode/starlette/issues/1336.
        """
        pass