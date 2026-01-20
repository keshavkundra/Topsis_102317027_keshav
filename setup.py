from setuptools import setup, find_packages
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="topsis-keshav-102317027",
    version="1.0.5",  
    author="Keshav Kundra",
    author_email="kkundra_be23@thapar.edu",
    description="Topsis implementation for multi-criteria decision making",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/keshavkundra/Topsis_102317027_keshav",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "openpyxl"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Education",
        "Topic :: Scientific :: Mathematics",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "topsis=topsis.__main__:main"
        ]
    },
)
