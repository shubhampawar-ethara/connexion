"""
This module defines error handlers, operations that produce proper response problems.
"""
import logging
from .exceptions import ResolverProblem
logger = logging.getLogger('connexion.handlers')
RESOLVER_ERROR_ENDPOINT_RANDOM_DIGITS = 6

class ResolverErrorHandler:
    """
    Handler for responding to ResolverError.
    """

    def __init__(self, status_code, exception):
        self.status_code = status_code
        self.exception = exception

    @property
    def function(self):
        pass

    def handle(self, *args, **kwargs):
        pass

    @property
    def operation_id(self):
        pass

    @property
    def randomize_endpoint(self):
        pass

    def get_path_parameter_types(self):
        pass

    @property
    def uri_parser_class(self):
        pass

    @property
    def api(self):
        pass

    def get_mimetype(self):
        pass

    async def __call__(self, *args, **kwargs):
        raise ResolverProblem(detail=self.exception.args[0], status=self.status_code)