import logging
import typing as t
from jsonschema import Draft4Validator, ValidationError
from starlette.datastructures import Headers, UploadFile
from starlette.formparsers import FormParser, MultiPartParser
from starlette.types import Scope
from connexion.exceptions import BadRequestProblem, ExtraParameterProblem
from connexion.json_schema import Draft4RequestValidator, format_error_with_path
from connexion.uri_parsing import AbstractURIParser
from connexion.validators import AbstractRequestBodyValidator
logger = logging.getLogger('connexion.validators.form_data')

class FormDataValidator(AbstractRequestBodyValidator):
    """Request body validator for form content types."""

    def __init__(self, *, schema: dict, required=False, nullable=False, encoding: str, strict_validation: bool, uri_parser: t.Optional[AbstractURIParser]=None) -> None:
        super().__init__(schema=schema, required=required, nullable=nullable, encoding=encoding, strict_validation=strict_validation)
        self._uri_parser = uri_parser

    @property
    def _validator(self):
        pass

    @property
    def _form_parser_cls(self):
        pass

    async def _parse(self, stream: t.AsyncGenerator[bytes, None], scope: Scope) -> dict:
        pass

    def _validate(self, body: t.Any) -> t.Optional[dict]:
        pass

    def _validate_params_strictly(self, data: dict) -> None:
        pass

class MultiPartFormDataValidator(FormDataValidator):

    @property
    def _form_parser_cls(self):
        pass