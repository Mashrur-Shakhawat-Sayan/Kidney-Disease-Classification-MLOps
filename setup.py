from setuptools import setup, find_packages

setup(
    name="kidneyClassifier",
    version="0.0.1",
    author="Your Name",
    author_email="your.email@example.com",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
)