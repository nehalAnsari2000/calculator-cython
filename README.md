
# Cython Calculator

A high-performance calculator library implemented in Cython for fast mathematical operations. I build this just to learn how C/C++ runs under the hood in heavy libraries using Cython. Also I wanted to mimic a officail python library and learn how to build it and distribute it. This mini project was only and only for learning purpose. Feel free to install it and play with it. HAPPY LEARNING...

## 📦 Installation

### Method 1: Install from GitHub (Recommended)
```bash
pip install git+https://github.com/nehalAnsari2000/calculator-cython
```

### Method 2: Clone and Install
```bash
git clone https://github.com/nehalAnsari2000/calculator-cython
cd cython-calculator
pip install .
```

## 🚀 Quick Start

```python
from cython_calculator import py_add, py_sub, py_mul, py_div

# Basic arithmetic operations
print(py_add(10, 5))      # Output: 15
print(py_sub(10, 5))      # Output: 5
print(py_mul(10, 5))      # Output: 50
print(py_div(10, 4))      # Output: 2.5

# Use in calculations
result = py_add(py_mul(5, 3), py_div(10, 2))
print(result)             # Output: 20.0
```

## ⚡ Performance Features

- **Cython-accelerated** computations
- **Direct C-level execution** for maximum speed
- **Python-friendly API** with seamless integration

## 🔧 System Requirements

- **Python**: 3.6 or higher
- **OS**: Windows, Linux, or macOS
- **Dependencies**: Automatically installed with pip

## 📋 Available Functions

| Function | Description | Example Usage |
|----------|-------------|---------------|
| `py_add(x, y)` | Addition of two numbers | `py_add(5, 3) → 8` |
| `py_sub(x, y)` | Subtraction of two numbers | `py_sub(5, 3) → 2` |
| `py_mul(x, y)` | Multiplication of two numbers | `py_mul(5, 3) → 15` |
| `py_div(x, y)` | Division of two numbers | `py_div(5, 2) → 2.5` |

## ❓ Troubleshooting

### If installation fails:
```bash
# Ensure pip is updated
pip install --upgrade pip

# Try with --force-reinstall
pip install --force-reinstall git+https://github.com/nehalAnsari2000/calculator-cython
```

### If import fails:
```bash
# Check if package is installed
pip list | grep cython-calculator

# Reinstall if needed
pip uninstall cython-calculator
pip install git+https://github.com/nehalAnsari2000/calculator-cython
```

## 🛠 Development

To build from source:
```bash
git clone https://github.com/nehalAnsari2000/calculator-cython
cd cython-calculator
pip install -e .
```
