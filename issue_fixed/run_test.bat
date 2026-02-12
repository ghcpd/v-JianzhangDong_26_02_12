@echo off
call .\.venv\Scripts\activate
python auto_test.py
type logs\test_run.log
