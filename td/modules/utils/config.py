"""
TouchDesigner MCP Web Server Configuration Module
Provides API endpoint definitions and HTTP status code settings
"""

import os

# LogLevel.DEBUG logging. Quiet by default so the textport isn't flooded with
# per-route / per-request debug output on startup. Set TD_MCP_DEBUG=1 in the
# environment to re-enable verbose logging.
DEBUG = os.environ.get("TD_MCP_DEBUG", "0") == "1"
