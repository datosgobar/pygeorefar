"""Setup configuration for pygeorefar"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="pygeorefar",
    version="0.1.0",
    author="Datos de la Nación",
    author_email="datosargentina@jefatura.gob.ar",
    description="Cliente Python para API Georef Argentina V2",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/datosgobar/pygeorefar",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=3.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.950",
        ],
    },
    entry_points={
        "console_scripts": [
            "pygeorefar=src.cli:main",
        ],
    },
    include_package_data=True,
    keywords="georef argentina geographic data api client",
    project_urls={
        "Bug Reports": "https://github.com/datosgobar/pygeorefar/issues",
        "Documentation": "https://apis.datos.gob.ar/georef",
        "Source Code": "https://github.com/datosgobar/pygeorefar",
    },
)
