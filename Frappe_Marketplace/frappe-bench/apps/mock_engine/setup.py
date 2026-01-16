from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

# get version from __version__ variable in mock_engine/__init__.py
from mock_engine import __version__ as version

setup(
    name="mock_engine",
    version=version,
    description="Frappe Mock Data Generator using AI",
    author="Mock Engine",
    author_email="info@mock-engine.com",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires,
    python_requires=">=3.10",
)
