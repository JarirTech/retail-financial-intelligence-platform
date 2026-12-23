import sys
from pathlib import Path


# Checking Python version
def test_python_version():
    assert sys.version_info[:2] == (3, 12)


# Checking required packages
def test_required_packages():
    import requests
    import pandas
    import numpy
    import dotenv
    import supabase


# Checking required files
def test_required_files():
    assert Path("requirements.txt").is_file()
    assert Path(".env.example").is_file()
    assert Path("pytest.ini").is_file()
