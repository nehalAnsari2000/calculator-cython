from setuptools import setup, Extension
from Cython.Build import cythonize

extensions = [
    Extension(
        "cython_calculator.calculator_wrapper",
        sources=["cython_calculator/calculator_wrapper.pyx", "cython_calculator/calculator.c"],
        include_dirs=["cython_calculator"],
    )
]

setup(
    name="calculator-cython",
    version="0.1.0",
    author="Nehal Ansari",
    author_email="nehalansari3112@gmail.com",
    description="A simple calculator with C and Cython",
    # Explicitly list the package. It's in the current directory.
    packages=["cython_calculator"],
    # Build the Cython extensions
    ext_modules=cythonize(extensions, compiler_directives={'language_level': "3"}),
    # Cython is required to build the project
    install_requires=[],
)
