"""
Module containing all code related to json schema validation.
"""
import contextlib
import io
import os
import typing as t
import urllib.parse
import urllib.request
from collections.abc import Mapping
from copy import deepcopy
import requests
import yaml
from jsonschema import Draft4Validator, RefResolver
from jsonschema.exceptions import RefResolutionError, ValidationError
from jsonschema.validators import extend
from .utils import deep_get

class ExtendedSafeLoader(yaml.SafeLoader):
    """Extends the yaml SafeLoader to coerce all keys to string so the result is valid json."""

    def __init__(self, stream):
        self.original_construct_mapping = self.construct_mapping
        self.construct_mapping = self.extended_construct_mapping
        super().__init__(stream)

    def extended_construct_mapping(self, node, deep=False):
        pass

class FileHandler:
    """Handler to resolve file refs."""

    def __call__(self, uri):
        filepath = self._uri_to_path(uri)
        with open(filepath) as fh:
            return yaml.load(fh, ExtendedSafeLoader)

    @staticmethod
    def _uri_to_path(uri):
        pass

class URLHandler:
    """Handler to resolve url refs."""

    def __call__(self, uri):
        response = requests.get(uri)
        response.raise_for_status()
        data = io.StringIO(response.text)
        with contextlib.closing(data) as fh:
            return yaml.load(fh, ExtendedSafeLoader)
handlers = {'http': URLHandler(), 'https': URLHandler(), 'file': FileHandler(), '': FileHandler()}

def resolve_refs(spec, store=None, base_uri=''):
    """
    Resolve JSON references like {"$ref": <some URI>} in a spec.
    Optionally takes a store, which is a mapping from reference URLs to a
    dereferenced objects. Prepopulating the store can avoid network calls.
    """
    pass

def format_error_with_path(exception: ValidationError) -> str:
    """Format a `ValidationError` with path to error."""
    pass

def allow_nullable(validation_fn: t.Callable) -> t.Callable:
    """Extend an existing validation function, so it allows nullable values to be null."""
    pass

def validate_writeOnly(validator, wo, instance, schema):
    pass
NullableTypeValidator = allow_nullable(Draft4Validator.VALIDATORS['type'])
NullableEnumValidator = allow_nullable(Draft4Validator.VALIDATORS['enum'])
Draft4RequestValidator = extend(Draft4Validator, {'type': NullableTypeValidator, 'enum': NullableEnumValidator})
Draft4ResponseValidator = extend(Draft4Validator, {'type': NullableTypeValidator, 'enum': NullableEnumValidator, 'writeOnly': validate_writeOnly, 'x-writeOnly': validate_writeOnly})