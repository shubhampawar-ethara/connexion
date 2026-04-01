"""
This module defines functionality specific to the Flask framework.
"""
import functools
import random
import re
import string
import typing as t
import flask
import werkzeug.routing
from connexion import jsonifier
from connexion.frameworks.abstract import Framework
from connexion.lifecycle import WSGIRequest
from connexion.uri_parsing import AbstractURIParser

class Flask(Framework):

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
    def get_request(*, uri_parser: AbstractURIParser, **kwargs) -> WSGIRequest:
        pass
PATH_PARAMETER = re.compile('\\{([^}]*)\\}')
PATH_PARAMETER_CONVERTERS = {'integer': 'int', 'number': 'float', 'path': 'path'}

def flaskify_endpoint(identifier, randomize=None):
    """
    Converts the provided identifier in a valid flask endpoint name

    :type identifier: str
    :param randomize: If specified, add this many random characters (upper case
        and digits) to the endpoint name, separated by a pipe character.
    :type randomize: int | None
    :rtype: str

    """
    pass

def convert_path_parameter(match, types):
    pass

def flaskify_path(swagger_path, types=None):
    """
    Convert swagger path templates to flask path templates

    :type swagger_path: str
    :type types: dict
    :rtype: str

    >>> flaskify_path('/foo-bar/{my-param}')
    '/foo-bar/<my_param>'

    >>> flaskify_path('/foo/{someint}', {'someint': 'int'})
    '/foo/<int:someint>'
    """
    pass

class FlaskJSONProvider(flask.json.provider.DefaultJSONProvider):
    """Custom JSONProvider which adds connexion defaults on top of Flask's"""

    @jsonifier.wrap_default
    def default(self, o):
        pass

class NumberConverter(werkzeug.routing.BaseConverter):
    """Flask converter for OpenAPI number type"""
    regex = '[+-]?[0-9]*(?:\\.[0-9]*)?'

    def to_python(self, value):
        pass

class IntegerConverter(werkzeug.routing.BaseConverter):
    """Flask converter for OpenAPI integer type"""
    regex = '[+-]?[0-9]+'

    def to_python(self, value):
        pass