from pathlib import Path

from setuptools import find_packages, setup


ROOT = Path(__file__).parent

setup(
    name="curlyb",
    version="0.1.0",
    author="Varad Gotkhindikar",
    author_email="varad7611@gmail.com",
    description="A small Python-powered language with C-style curly-brace blocks",
    long_description=(ROOT / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[],
    entry_points={"console_scripts": ["curlyb=curlyb.cli:main"]},
    keywords=["python", "curlyb", "programming language", "interpreter", "curly braces", "syntax", "varad-7611"],
    classifiers=[
        "Development Status :: 1 - Planning",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Operating System :: Unix",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: Microsoft :: Windows",
    ],
)
