"""
This module defines a command-line interface (CLI) that runs an OpenAPI specification to be a
starting point for developing your API with Connexion.
"""
import argparse
import importlib.metadata
import logging
import os
import sys
import typing as t
import connexion
from connexion.apps import AbstractApp
from connexion.mock import MockResolver
from connexion.options import SwaggerUIOptions
logger = logging.getLogger(__name__)
FLASK_APP = 'flask'
ASYNC_APP = 'async'
AVAILABLE_APPS = {FLASK_APP: 'connexion.apps.flask.FlaskApp', ASYNC_APP: 'connexion.apps.asynchronous.AsyncApp'}

def run(app: AbstractApp, args: argparse.Namespace):
    pass
parser = argparse.ArgumentParser()
parser.add_argument('--version', action='version', version=f"Connexion {importlib.metadata.version('connexion')}")
subparsers = parser.add_subparsers()
run_parser = subparsers.add_parser('run')
run_parser.set_defaults(func=run)
run_parser.add_argument('spec_file', help='Path to OpenAPI specification.')
run_parser.add_argument('base_module_path', nargs='?', help='Root directory of handler code.')
run_parser.add_argument('-p', '--port', default=5000, type=int, help='Port to listen on.')
run_parser.add_argument('-H', '--host', default='127.0.0.1', type=str, help='Host interface to bind on.')
run_parser.add_argument('--stub', action='store_true', help='Returns status code 501, and `Not Implemented Yet` payload, for the endpoints which handlers are not found.')
run_parser.add_argument('--mock', choices=['all', 'notimplemented'], help='Returns example data for all endpoints or for which handlers are not found.')
run_parser.add_argument('--swagger-ui-path', help='Personalize what URL path the API console UI will be mounted.', default='/ui')
run_parser.add_argument('--swagger-ui-template-dir', help='Path to a customized API console UI dashboard.')
run_parser.add_argument('--auth-all-paths', help='Enable authentication to paths not defined in the spec.', action='store_true')
run_parser.add_argument('--validate-responses', help='Enable validation of response values from operation handlers.', action='store_true')
run_parser.add_argument('--strict-validation', help='Enable strict validation of request payloads.', action='store_true')
run_parser.add_argument('-v', '--verbose', help='Show verbose information.', action='count', default=0)
run_parser.add_argument('--base-path', help='Override the basePath in the API spec.')
run_parser.add_argument('--app-framework', '-f', choices=list(AVAILABLE_APPS), default=ASYNC_APP, help='The app framework used to run the server')

def create_app(args: t.Optional[argparse.Namespace]=None) -> AbstractApp:
    """Runs a server compliant with a OpenAPI/Swagger Specification file."""
    pass

def main(argv: t.Optional[t.List[str]]=None) -> None:
    pass