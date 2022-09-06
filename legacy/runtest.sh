#!/bin/sh
#pre-commit run -a
python -m unittest discover -s tests -p 'test_*.py'
