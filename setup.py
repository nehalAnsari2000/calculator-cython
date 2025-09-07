from setuptools import setup, Extension
from Cython.Build import cythonize

extensions = [
    Extension(
        "calculator_wrapper",
        sources=["src/calculator_wrapper.pyx", "src/calculator.c"],
        include_dirs=["src"],
    )
]

setup(
    name="hybrid_calculator",
    ext_modules=cythonize(extensions),
)
