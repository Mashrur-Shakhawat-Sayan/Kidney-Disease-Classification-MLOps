from setuptools import setup, find_packages

setup(
    name="kidneyClassifier",
    version="0.0.1",
    author="Mashrur Shakhawat Sayan",
    author_email="shakhawatsayan123@gmail.com",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
)