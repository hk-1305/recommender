from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="RECOMMENDER",
    version="0.1",
    author="Harshita K",
    packages=find_packages(),
    install_requires = requirements,
)