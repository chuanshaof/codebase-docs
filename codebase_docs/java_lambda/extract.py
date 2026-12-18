#!/usr/bin/env python3
"""Stage 1 for Java AWS Lambda code: repo -> graph.json, with the Java front end of the spring stack.

Usage: python extract.py <repo> [<repo2> ...] [-o out/graph.json]

Same parser and graph as codebase_docs/spring/extract.py (handlers, deploy config, SDK clients, DynamoDB);
only meta.stack differs, so the docs use the Lambda wording in codebase_docs/java_lambda/rules.py.
"""
import importlib.util
import sys
from pathlib import Path

path = Path(__file__).resolve().parents[1] / 'spring' / 'extract.py'
spec = importlib.util.spec_from_file_location('extract', path)
java = importlib.util.module_from_spec(spec)
sys.modules['extract'] = java  # kotlin.py init() takes the module object
spec.loader.exec_module(java)
java.STACK = 'java_lambda'

if __name__ == '__main__':
    java.main()
