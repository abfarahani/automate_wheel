"""Tests for the utils module."""

import platform
import pytest
from sample_package import greet
from sample_package.utils import get_platform_info


def test_greet():
    """Test the greet function."""
    result = greet("Alice")
    assert "Alice" in result
    assert platform.system() in result


def test_greet_empty_name():
    """Test greet with empty string."""
    result = greet("")
    assert "Hello," in result


def test_get_platform_info():
    """Test get_platform_info returns correct structure."""
    info = get_platform_info()
    
    # Check that all expected keys are present
    assert "system" in info
    assert "release" in info
    assert "version" in info
    assert "machine" in info
    assert "processor" in info
    
    # Check that values are strings (or processor can be empty)
    assert isinstance(info["system"], str)
    assert isinstance(info["release"], str)
    assert isinstance(info["version"], str)
    assert isinstance(info["machine"], str)
    assert isinstance(info["processor"], str)
    
    # System should be one of the known platforms
    assert info["system"] in ["Windows", "Linux", "Darwin", "Java"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])