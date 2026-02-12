#!/usr/bin/env python
"""
Auto test runner that executes all tests and logs results to logs/test_run.log
"""

import subprocess
import sys
import os
from pathlib import Path
from datetime import datetime
import json

def create_logs_directory():
    """Create logs directory if it doesn't exist"""
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    return logs_dir

def get_log_file():
    """Get the log file path"""
    logs_dir = create_logs_directory()
    return logs_dir / "test_run.log"

def log_message(message, log_file):
    """Log a message to both console and file"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_message = f"[{timestamp}] {message}"
    print(formatted_message)
    with open(log_file, "a") as f:
        f.write(formatted_message + "\n")

def run_tests():
    """Run all pytest tests"""
    log_file = get_log_file()
    
    # Clear previous log
    with open(log_file, "w") as f:
        f.write("")
    
    log_message("=" * 70, log_file)
    log_message("TEST RUN STARTED", log_file)
    log_message("=" * 70, log_file)
    log_message(f"Python version: {sys.version}", log_file)
    log_message(f"Working directory: {os.getcwd()}", log_file)
    log_message("", log_file)
    
    # Discover and run tests
    test_dir = Path("tests")
    if not test_dir.exists():
        log_message("ERROR: tests directory not found!", log_file)
        return False
    
    test_files = sorted(test_dir.glob("test_*.py"))
    if not test_files:
        log_message("ERROR: No test files found in tests directory", log_file)
        return False
    
    log_message(f"Found {len(test_files)} test files:", log_file)
    for test_file in test_files:
        log_message(f"  - {test_file}", log_file)
    log_message("", log_file)
    
    # Run pytest with verbose output
    try:
        log_message("Running pytest...", log_file)
        log_message("-" * 70, log_file)
        
        cmd = [
            sys.executable,
            "-m",
            "pytest",
            "tests/",
            "-v",
            "--tb=short",
            "-ra"
        ]
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )
        
        # Log pytest output
        if result.stdout:
            for line in result.stdout.split("\n"):
                log_message(line, log_file)
        
        if result.stderr:
            for line in result.stderr.split("\n"):
                if line.strip():
                    log_message(f"STDERR: {line}", log_file)
        
        log_message("-" * 70, log_file)
        log_message("", log_file)
        
        # Summary
        if result.returncode == 0:
            log_message("✓ ALL TESTS PASSED", log_file)
            log_message("=" * 70, log_file)
            return True
        else:
            log_message(f"✗ TESTS FAILED (exit code: {result.returncode})", log_file)
            log_message("=" * 70, log_file)
            return False
            
    except Exception as e:
        log_message(f"ERROR running tests: {str(e)}", log_file)
        log_message("=" * 70, log_file)
        return False

def main():
    """Main entry point"""
    success = run_tests()
    
    # Also print where logs are saved
    log_file = get_log_file()
    print(f"\nTest results logged to: {log_file.absolute()}")
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
