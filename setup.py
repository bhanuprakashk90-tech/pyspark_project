from setuptools import setup, find_packages

setup(
    name="pyspark-project",
    version="1.0.0",
    packages=find_packages(exclude=["tests*"]),
    python_requires=">=3.9",
    install_requires=[
        "pyspark>=3.5.0",
        "pyyaml>=6.0",
        "python-dotenv>=1.0",
    ],
)
