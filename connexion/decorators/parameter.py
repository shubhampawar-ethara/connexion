"""
This module defines a decorator to convert request parameters to arguments for the view function.
"""
import abc
import asyncio
import builtins
import functools
import keyword
import logging
import re
import typing as t
from copy import copy, deepcopy
import inflection
from connexion.context import context, operation
from connexion.frameworks.abstract import Framework
from connexion.http_facts import FORM_CONTENT_TYPES
from connexion.lifecycle import ConnexionRequest, WSGIRequest
from connexion.operations import AbstractOperation, Swagger2Operation
from connexion.utils import deep_merge, inspect_function_arguments, is_null, is_nullable, make_type
logger = logging.getLogger(__name__)
CONTEXT_NAME = 'context_'

class BaseParameterDecorator:

    def __init__(self, *, framework: t.Type[Framework], pythonic_params: bool=False) -> None:
        self.framework = framework
        self.sanitize_fn = pythonic if pythonic_params else sanitized

    def _maybe_get_body(self, request: t.Union[WSGIRequest, ConnexionRequest], *, arguments: t.List[str], has_kwargs: bool) -> t.Any:
        pass

    @abc.abstractmethod
    def __call__(self, function: t.Callable) -> t.Callable:
        raise NotImplementedError

class SyncParameterDecorator(BaseParameterDecorator):

    def __call__(self, function: t.Callable) -> t.Callable:
        unwrapped_function = unwrap_decorators(function)
        arguments, has_kwargs = inspect_function_arguments(unwrapped_function)

        @functools.wraps(function)
        def wrapper(request: WSGIRequest) -> t.Any:
            request_body = self._maybe_get_body(request, arguments=arguments, has_kwargs=has_kwargs)
            kwargs = prep_kwargs(request, request_body=request_body, files=request.files(), arguments=arguments, has_kwargs=has_kwargs, sanitize=self.sanitize_fn)
            return function(**kwargs)
        return wrapper

class AsyncParameterDecorator(BaseParameterDecorator):

    def __call__(self, function: t.Callable) -> t.Callable:
        unwrapped_function = unwrap_decorators(function)
        arguments, has_kwargs = inspect_function_arguments(unwrapped_function)

        @functools.wraps(function)
        async def wrapper(request: ConnexionRequest) -> t.Any:
            request_body = self._maybe_get_body(request, arguments=arguments, has_kwargs=has_kwargs)
            while asyncio.iscoroutine(request_body):
                request_body = await request_body
            kwargs = prep_kwargs(request, request_body=request_body, files=await request.files(), arguments=arguments, has_kwargs=has_kwargs, sanitize=self.sanitize_fn)
            return await function(**kwargs)
        return wrapper

def prep_kwargs(request: t.Union[WSGIRequest, ConnexionRequest], *, request_body: t.Any, files: t.Dict[str, t.Any], arguments: t.List[str], has_kwargs: bool, sanitize: t.Callable) -> dict:
    pass

def unwrap_decorators(function: t.Callable) -> t.Callable:
    """Unwrap decorators to return the original function."""
    pass

def snake_and_shadow(name: str) -> str:
    """
    Converts the given name into Pythonic form. Firstly it converts CamelCase names to snake_case. Secondly it looks to
    see if the name matches a known built-in and if it does it appends an underscore to the name.
    :param name: The parameter name
    """
    pass

def sanitized(name: str) -> str:
    pass

def pythonic(name: str) -> str:
    pass

def get_arguments(operation: AbstractOperation, *, path_params: dict, query_params: dict, body: t.Any, files: dict, arguments: t.List[str], has_kwargs: bool, sanitize: t.Callable, content_type: str) -> t.Dict[str, t.Any]:
    """
    get arguments for handler function
    """
    pass

def _get_path_arguments(path_params: dict, *, operation: AbstractOperation, sanitize: t.Callable) -> dict:
    """
    Extract handler function arguments from path parameters
    """
    pass

def _get_val_from_param(value: t.Any, param_definitions: t.Dict[str, dict]) -> t.Any:
    """Cast a value according to its definition in the specification."""
    pass

def _get_query_arguments(query_params: dict, *, operation: AbstractOperation, arguments: t.List[str], has_kwargs: bool, sanitize: t.Callable) -> dict:
    """
    extract handler function arguments from the query parameters
    """
    pass

def _get_query_defaults(query_definitions: t.Dict[str, dict]) -> t.Dict[str, t.Any]:
    """Get the default values for the query parameter from the parameter definition."""
    pass

def _get_default_obj(schema: dict) -> dict:
    pass

def _build_default_obj_recursive(properties: dict, default_object: dict) -> dict:
    """takes disparate and nested default keys, and builds up a default object"""
    pass

def _query_args_helper(query_definitions: dict, query_arguments: dict, function_arguments: t.List[str], has_kwargs: bool, sanitize: t.Callable) -> dict:
    pass

def _get_body_argument(body: t.Any, *, operation: AbstractOperation, arguments: t.List[str], has_kwargs: bool, sanitize: t.Callable, content_type: str) -> dict:
    pass

def _get_body_argument_json(body: t.Any, *, operation: AbstractOperation, content_type: str) -> t.Any:
    pass

def _get_body_argument_form(body: dict, *, operation: AbstractOperation, content_type: str) -> dict:
    pass

def _get_typed_body_values(body_arg, body_props, additional_props):
    """
    Return a copy of the provided body_arg dictionary
    whose values will have the appropriate types
    as defined in the provided schemas.

    :type body_arg: type dict
    :type body_props: dict
    :type additional_props: dict|bool
    :rtype: dict
    """
    pass

def _get_file_arguments(files, arguments, body_schema: dict, has_kwargs=False):
    pass