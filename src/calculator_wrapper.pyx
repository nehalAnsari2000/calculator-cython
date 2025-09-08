cdef extern from "calculator.h":
    double add(double a, double b)
    double sub(double a, double b)
    double mul(double a, double b)
    double divide(double a, double b)

def py_add(double a, double b):
    return add(a, b)

def py_sub(double a, double b):
    return sub(a, b)

def py_mul(double a, double b):
    return mul(a, b)

def py_div(double a, double b):
    return divide(a, b)
