import collections
import copy
import logging
from jsonschema import Draft4Validator, ValidationError
from connexion.exceptions import BadRequestProblem, ExtraParameterProblem
from connexion.lifecycle import ConnexionRequest
from connexion.utils import boolean, is_null, is_nullable
logger = logging.getLogger('connexion.validators.parameter')
TYPE_MAP = {'integer': int, 'number': float, 'boolean': boolean, 'object': dict}
try:
    draft4_format_checker = Draft4Validator.FORMAT_CHECKER
except AttributeError:
    from jsonschema import draft4_format_checker

class ParameterValidator:

    def __init__(self, parameters, uri_parser, strict_validation=False, security_query_params=None):
        """
        :param parameters: List of request parameter dictionaries
        :param uri_parser: class to use for uri parsing
        :param strict_validation: Flag indicating if parameters not in spec are allowed
        :param security_query_params: List of query parameter names used for security.
            These parameters will be ignored when checking for extra parameters in case of
            strict validation.
        """
        self.parameters = collections.defaultdict(list)
        for p in parameters:
            self.parameters[p['in']].append(p)
        self.uri_parser = uri_parser
        self.strict_validation = strict_validation
        self.security_query_params = set(security_query_params or [])

    @staticmethod
    def validate_parameter(parameter_type, value, param, param_name=None):
        pass

    @staticmethod
    def validate_parameter_list(request_params, spec_params):
        pass

    def validate_query_parameter_list(self, request, security_params=None):
        pass

    def validate_query_parameter(self, param, request):
        """
        Validate a single query parameter (request.args in Flask)

        :type param: dict
        :rtype: str
        """
        pass

    def validate_path_parameter(self, param, request):
        pass

    def validate_header_parameter(self, param, request):
        pass

    def validate_cookie_parameter(self, param, request):
        pass

    def validate(self, scope):
        pass

    def validate_request(self, request):
        pass