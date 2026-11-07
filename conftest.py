# conftest.py - Root conftest for ECP test suite
# Sets up environment variables and fixtures before test collection

import os
import sys

# Ensure test isolation secrets are set BEFORE any module imports
os.environ.setdefault("SECRET_KEY", "pytest_isolation_secret_key_0123456789_abcdef")
os.environ.setdefault("ENVIRONMENT", "testing")
os.environ.setdefault("REDIS_URL", "redis://localhost:6379/15")
os.environ.setdefault("POSTGRES_URL", "postgresql://user:pass@localhost:5432/ecp_test")
os.environ.setdefault("DATABASE_URL", "postgresql://user:pass@localhost:5432/ecp_test")

# Ensure the project root is in the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))