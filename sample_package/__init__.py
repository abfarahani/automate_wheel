"""
Sample Package - A simple example for demonstrating cross-platform wheel building.

This package provides basic mathematical utilities.
"""

__version__ = "0.1.0"
__author__ = "Your Name"

from .calculator import Calculator
from .utils import greet

__all__ = ["Calculator", "greet"]