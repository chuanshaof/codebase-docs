"""What the shared core needs to know about Java AWS Lambda code: the Java conventions of the spring stack, Lambda wording.

The code is read by the same Java front end as Spring, so naming, annotation and persistence rules are the spring ones
(a Lambda project can use JPA or Spring Cloud Function too). Only the text a reader sees differs.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location('spring_rules', Path(__file__).resolve().parents[1] / 'spring' / 'rules.py')
_spring = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_spring)
globals().update({k: v for k, v in vars(_spring).items() if not k.startswith('_')})

# --- the prompt (core/ask.py) and page text (core/report.py, core/docs.py)
PROMPT_STACK = 'Java (AWS Lambda)'
PROMPT_PROJECT = 'Java Lambda project'
NOT_VISIBLE = 'deploy-time wiring (event sources, IAM, environment values), reflection, other functions outside this repo'
UNUSED_CAVEAT = 'deploy config, reflection and other functions'
