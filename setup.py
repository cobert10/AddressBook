from setuptools import setup, find_packages

setup(
    name="addressbook",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "fastapi",
        "uvicorn",
        "sqlalchemy",
        "python-dotenv",
        "geopy",
        "pydantic",
        "pydantic-settings",
    ],
)
