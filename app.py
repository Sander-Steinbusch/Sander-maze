import logging
import os

# Must run before the Flask app is imported so that Flask gets instrumented.
if os.getenv("APPLICATIONINSIGHTS_CONNECTION_STRING"):
    from azure.monitor.opentelemetry import configure_azure_monitor
    from opentelemetry.instrumentation.logging.handler import LoggingHandler

    configure_azure_monitor()
    # Keep DEBUG records out of Application Insights.
    for handler in logging.getLogger().handlers:
        if isinstance(handler, LoggingHandler):
            handler.setLevel(logging.INFO)

from document_analyzer.api import api
from waitress import serve
from document_analyzer.configuration import get_arguments

if __name__ == "__main__":
    args = get_arguments()

    if args.verbose:
        print("Application started")

    serve(api, host="0.0.0.0", port=args.port)
