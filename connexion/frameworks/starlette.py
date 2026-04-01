import functools
import re
import typing as t
import starlette.convertors
from starlette.responses import JSONResponse as StarletteJSONResponse
from starlette.responses import Response as StarletteResponse
from starlette.types import Receive, Scope
from connexion.frameworks.abstract import Framework
from connexion.lifecycle import ConnexionRequest
from connexion.uri_parsing import AbstractURIParser

class Starlette(Framework):

    @staticmethod
    def is_framework_response(response: t.Any) -> bool:
        pass

    @classmethod
    def connexion_to_framework_response(cls, response):
        pass

    @classmethod
    def build_response(cls, data: t.Any, *, content_type: t.Optional[str]=None, headers: t.Optional[dict]=None, status_code: int=None):
        pass

    @staticmethod
    def get_request(*, scope: Scope, receive: Receive, uri_parser: AbstractURIParser, **kwargs) -> ConnexionRequest:
        pass
PATH_PARAMETER = re.compile('\\{([^}]*)\\}')
PATH_PARAMETER_CONVERTERS = {'integer': 'int', 'number': 'float', 'path': 'path'}

def convert_path_parameter(match, types):
    pass

def starlettify_path(swagger_path, types=None):
    """
    Convert swagger path templates to flask path templates

    :type swagger_path: str
    :type types: dict
    :rtype: str

    >>> starlettify_path('/foo-bar/{my-param}')
    '/foo-bar/{my_param}'

    >>> starlettify_path('/foo/{someint}', {'someint': 'int'})
    '/foo/{someint:int}'
    """
    pass

class FloatConverter(starlette.convertors.FloatConvertor):
    """Starlette converter for OpenAPI number type"""
    regex = '[+-]?[0-9]*(\\.[0-9]*)?'

class IntegerConverter(starlette.convertors.IntegerConvertor):
    """Starlette converter for OpenAPI integer type"""
    regex = '[+-]?[0-9]+'