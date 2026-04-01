"""
This module defines interfaces for requests and responses used in Connexion for authentication,
validation, serialization, etc.
"""
import typing as t
from collections import defaultdict
from python_multipart.multipart import parse_options_header
from starlette.datastructures import UploadFile
from starlette.requests import Request as StarletteRequest
from werkzeug import Request as WerkzeugRequest
from connexion.http_facts import FORM_CONTENT_TYPES
from connexion.utils import is_json_mimetype

class _RequestInterface:

    @property
    def context(self) -> t.Dict[str, t.Any]:
        """The connexion context of the current request cycle."""
        pass

    @property
    def content_type(self) -> str:
        """The content type included in the request headers."""
        pass

    @property
    def mimetype(self) -> str:
        """The content type included in the request headers stripped from any optional character
        set encoding"""
        pass

    @property
    def path_params(self) -> t.Dict[str, t.Any]:
        """Path parameters exposed as a dictionary"""
        pass

    @property
    def query_params(self) -> t.Dict[str, t.Any]:
        """Query parameters exposed as a dictionary"""
        pass

    def form(self) -> t.Union[t.Dict[str, t.Any], t.Awaitable[t.Dict[str, t.Any]]]:
        """Form data, including files."""
        pass

    def files(self) -> t.Dict[str, t.Any]:
        """Files included in the request."""
        pass

    def json(self) -> dict:
        """Json data included in the request."""
        pass

    def get_body(self) -> t.Any:
        """Get body based on the content type. This returns json data for json content types,
        form data for form content types, and bytes for all others. If the bytes data is empty,
        :code:`None` is returned instead."""
        pass

class WSGIRequest(_RequestInterface):

    def __init__(self, werkzeug_request: WerkzeugRequest, uri_parser=None, view_args=None):
        self._werkzeug_request = werkzeug_request
        self.uri_parser = uri_parser
        self.view_args = view_args
        self._context = None
        self._path_params = None
        self._query_params = None
        self._form = None
        self._body = None

    @property
    def context(self):
        pass

    @property
    def content_type(self) -> str:
        pass

    @property
    def mimetype(self) -> str:
        pass

    @property
    def path_params(self):
        pass

    @property
    def query_params(self):
        pass

    def form(self):
        pass

    def files(self):
        pass

    def json(self):
        pass

    def get_body(self):
        pass

    def __getattr__(self, item):
        return getattr(self._werkzeug_request, item)

class ConnexionRequest(_RequestInterface):
    """
    Implementation of the Connexion :code:`_RequestInterface` representing an ASGI request.

    .. attribute:: _starlette_request
        :noindex:

        This class wraps a Starlette `Request <https://www.starlette.io/requests/#request>`_,
        and provides access to its attributes by proxy.

    """

    def __init__(self, *args, uri_parser=None, **kwargs):
        if not hasattr(self, '_starlette_request'):
            self._starlette_request = StarletteRequest(*args, **kwargs)
        self.uri_parser = uri_parser
        self._context = None
        self._mimetype = None
        self._path_params = None
        self._query_params = None
        self._form = None
        self._files = None

    @classmethod
    def from_starlette_request(cls, request: StarletteRequest, uri_parser=None) -> 'ConnexionRequest':
        pass

    @property
    def context(self):
        pass

    @property
    def content_type(self):
        pass

    @property
    def mimetype(self):
        pass

    @property
    def path_params(self) -> t.Dict[str, t.Any]:
        pass

    @property
    def query_params(self):
        pass

    async def form(self):
        pass

    async def files(self):
        pass

    async def _split_form_files(self):
        pass

    async def json(self):
        pass

    async def get_body(self):
        pass

    def __getattr__(self, item):
        if self.__getattribute__('_starlette_request'):
            return getattr(self._starlette_request, item)

class ConnexionResponse:
    """Connexion interface for a response."""

    def __init__(self, status_code=200, mimetype=None, content_type=None, body=None, headers=None, is_streamed=False):
        self.status_code = status_code
        self.mimetype = mimetype
        self.content_type = content_type
        self.body = body
        self.headers = headers or {}
        if content_type:
            self.headers.update({'Content-Type': content_type})
        self.is_streamed = is_streamed