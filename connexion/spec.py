"""
This module defines Python interfaces for OpenAPI specifications.
"""
import abc
import copy
import json
import os
import pathlib
import pkgutil
import typing as t
from collections.abc import Mapping
from urllib.parse import urlsplit
import jinja2
import jsonschema
import yaml
from jsonschema import Draft4Validator
from jsonschema.validators import extend as extend_validator
from .exceptions import InvalidSpecification
from .json_schema import NullableTypeValidator, URLHandler, resolve_refs
from .operations import AbstractOperation, OpenAPIOperation, Swagger2Operation
from .utils import deep_get
validate_properties = Draft4Validator.VALIDATORS['properties']

def create_spec_validator(spec: dict) -> Draft4Validator:
    """Create a Validator to validate an OpenAPI spec against the OpenAPI schema.

    :param spec: specification to validate
    """
    pass
NO_SPEC_VERSION_ERR_MSG = 'Unable to get the spec version.\nYou are missing either \'"swagger": "2.0"\' or \'"openapi": "3.0.0"\'\nfrom the top level of your spec.'

def canonical_base_path(base_path):
    """
    Make given "basePath" a canonical base URL which can be prepended to paths starting with "/".
    """
    pass

class Specification(Mapping):
    operation_cls: t.Type[AbstractOperation]

    def __init__(self, raw_spec, *, base_uri=''):
        self._raw_spec = copy.deepcopy(raw_spec)
        self._set_defaults(raw_spec)
        self._validate_spec(raw_spec)
        self._spec = resolve_refs(raw_spec, base_uri=base_uri)
        self._base_uri = base_uri

    @classmethod
    @abc.abstractmethod
    def _set_defaults(cls, spec):
        """set some default values in the spec"""
        pass

    @classmethod
    def _validate_spec(cls, spec):
        """validate spec against schema"""
        pass

    def get_path_params(self, path):
        pass

    def get_operation(self, path, method):
        pass

    @property
    def raw(self):
        pass

    @property
    def spec(self):
        pass

    @property
    def version(self):
        pass

    @property
    def security(self):
        pass

    @property
    @abc.abstractmethod
    def security_schemes(self):
        pass

    def __getitem__(self, k):
        return self._spec[k]

    def __iter__(self):
        return self._spec.__iter__()

    def __len__(self):
        return self._spec.__len__()

    @staticmethod
    def _load_spec_from_file(arguments, specification):
        """
        Loads a YAML specification file, optionally rendering it with Jinja2.

        :param arguments: passed to Jinja2 renderer
        :param specification: path to specification
        """
        pass

    @classmethod
    def from_file(cls, spec, *, arguments=None, base_uri=''):
        """
        Takes in a path to a YAML file, and returns a Specification
        """
        pass

    @classmethod
    def from_url(cls, spec, *, base_uri=''):
        """
        Takes in a path to a YAML file, and returns a Specification
        """
        pass

    @staticmethod
    def _get_spec_version(spec):
        pass

    @classmethod
    def from_dict(cls, spec, *, base_uri=''):
        """
        Takes in a dictionary, and returns a Specification
        """
        pass

    def clone(self):
        pass

    @classmethod
    def load(cls, spec, *, arguments=None):
        pass

    def with_base_path(self, base_path):
        pass

    @property
    @abc.abstractmethod
    def base_path(self):
        pass

    @base_path.setter
    @abc.abstractmethod
    def base_path(self, base_path):
        pass

class Swagger2Specification(Specification):
    """Python interface for a Swagger 2 specification."""
    yaml_name = 'swagger.yaml'
    operation_cls = Swagger2Operation
    openapi_schema = json.loads(pkgutil.get_data('connexion', 'resources/schemas/v2.0/schema.json'))

    @classmethod
    def _set_defaults(cls, spec):
        pass

    @property
    def produces(self):
        pass

    @property
    def consumes(self):
        pass

    @property
    def definitions(self):
        pass

    @property
    def parameter_definitions(self):
        pass

    @property
    def response_definitions(self):
        pass

    @property
    def security_schemes(self):
        pass

    @property
    def base_path(self):
        pass

    @base_path.setter
    def base_path(self, base_path):
        pass

class OpenAPISpecification(Specification):
    """Python interface for an OpenAPI 3 specification."""
    yaml_name = 'openapi.yaml'
    operation_cls = OpenAPIOperation
    openapi_schema = json.loads(pkgutil.get_data('connexion', 'resources/schemas/v3.0/schema.json'))

    @classmethod
    def _set_defaults(cls, spec):
        pass

    @property
    def security_schemes(self):
        pass

    @property
    def components(self):
        pass

    @property
    def base_path(self):
        pass

    @base_path.setter
    def base_path(self, base_path):
        pass