"""
This module contains a mock resolver that returns mock functions for operations it cannot resolve.
"""
import functools
import logging
from connexion.resolver import Resolution, Resolver, ResolverError
logger = logging.getLogger(__name__)

class MockResolver(Resolver):

    def __init__(self, mock_all):
        super().__init__()
        self.mock_all = mock_all
        self._operation_id_counter = 1

    def resolve(self, operation):
        """
        Mock operation resolver

        :type operation: connexion.operations.AbstractOperation
        """
        pass

    def mock_operation(self, operation, *args, **kwargs):
        pass