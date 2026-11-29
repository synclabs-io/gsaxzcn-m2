#!/usr/bin/python3
# WSR-BACKEND-ADAPTER (не изменять)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wsgiref.handlers import CGIHandler
from a2wsgi import ASGIMiddleware
from main import app
CGIHandler().run(ASGIMiddleware(app))
