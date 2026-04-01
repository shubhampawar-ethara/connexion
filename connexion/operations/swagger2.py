"""
This module defines a Swagger2Operation class, a Connexion operation specific for Swagger 2 specs.
"""
import logging
import typing as t
from http import HTTPStatus
from connexion.datastructures import NoContent
from connexion.exceptions import InvalidSpecification
from connexion.operations.abstract import AbstractOperation
from connexion.uri_parsing import Swagger2URIParser
from connexion.utils import build_example_from_schema, deep_get
logger = logging.getLogger('connexion.operations.swagger2')
COLLECTION_FORMAT_MAPPING = {'multi': {'style': 'form', 'explode': True}, 'csv': {'style': 'form', 'explode': False}, 'ssv': {'style': 'spaceDelimited', 'explode': False}, 'pipes': {'style': 'pipeDelimited', 'explode': False}}

class Swagger2Operation(AbstractOperation):
    """
    Exposes a Swagger 2.0 operation under the AbstractOperation interface.
    The primary purpose of this class is to provide the `function()` method
    to the API. A Swagger2Operation is plugged into the API with the provided
    (path, method) pair. It resolves the handler function for this operation
    with the provided resolver, and wraps the handler function with multiple
    decorators that provide security, validation, serialization,
    and deserialization.
    """

    def __init__(self, method, path, operation, resolver, app_produces, app_consumes, path_parameters=None, app_security=None, security_schemes=None, definitions=None, randomize_endpoint=None, uri_parser_class=None):
        """
        :param method: HTTP method
        :type method: str
        :param path: relative path to this operation
        :type path: str
        :param operation: swagger operation object
        :type operation: dict
        :param resolver: Callable that maps operationID to a function
        :type resolver: resolver.Resolver
        :param app_produces: list of content types the application can return by default
        :type app_produces: list
        :param app_consumes: list of content types the application consumes by default
        :type app_consumes: list
        :param path_parameters: Parameters defined in the path level
        :type path_parameters: list
        :param app_security: list of security rules the application uses by default
        :type app_security: list
        :param security_schemes: `Security Definitions Object
            <https://github.com/swagger-api/swagger-spec/blob/master/versions/2.0.md#security-definitions-object>`_
        :type security_schemes: dict
        :param definitions: `Definitions Object
            <https://github.com/swagger-api/swagger-spec/blob/master/versions/2.0.md#definitionsObject>`_
        :type definitions: dict
        :param randomize_endpoint: number of random characters to append to operation name
        :type randomize_endpoint: integer
        :param uri_parser_class: class to use for uri parsing
        :type uri_parser_class: AbstractURIParser
        """
        uri_parser_class = uri_parser_class or Swagger2URIParser
        self._router_controller = operation.get('x-swagger-router-controller')
        super().__init__(method=method, path=path, operation=operation, resolver=resolver, app_security=app_security, security_schemes=security_schemes, randomize_endpoint=randomize_endpoint, uri_parser_class=uri_parser_class)
        self._produces = operation.get('produces', app_produces)
        self._consumes = operation.get('consumes', app_consumes)
        self.definitions = definitions or {}
        self._parameters = operation.get('parameters', [])
        if path_parameters:
            self._parameters += path_parameters
        self._responses = operation.get('responses', {})

    @classmethod
    def from_spec(cls, spec, *args, path, method, resolver, **kwargs):
        pass

    @property
    def request_body(self) -> dict:
        pass

    @property
    def parameters(self):
        pass

    @property
    def consumes(self):
        pass

    @property
    def produces(self):
        pass

    def get_path_parameter_types(self):
        pass

    def with_definitions(self, schema):
        pass

    def response_schema(self, status_code=None, content_type=None):
        pass

    def example_response(self, status_code=None, *args, **kwargs):
        """
        Returns example response from spec
        """
        pass

    def body_name(self, content_type: t.Optional[str]=None) -> str:
        pass

    def body_schema(self, content_type: t.Optional[str]=None) -> dict:
        """
        The body schema definition for this operation.
        """
        pass

    def body_definition(self, content_type: t.Optional[str]=None) -> dict:
        """
        The body complete definition for this operation.

        **There can be one "body" parameter at most.**
        """
        pass

    def _transform_json(self, body_parameter: dict) -> dict:
        """Translate Swagger2 json parameters into OpenAPI 3 jsonschema spec."""
        pass

    def _transform_form(self, form_parameters: t.List[dict]) -> dict:
        """Translate Swagger2 form parameters into OpenAPI 3 jsonschema spec."""
        pass