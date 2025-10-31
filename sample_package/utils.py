"""Utility functions for the sample package."""

import platform


def greet(name: str) -> str:
    """
    Generate a greeting message.
    
    Args:
        name: The name to greet
        
    Returns:
        A greeting string with platform information
    """
    system = platform.system()
    return f"Hello, {name}! Running on {system}"


def get_platform_info() -> dict:
    """
    Get information about the current platform.
    
    Returns:
        Dictionary containing platform details
    """
    return {
        "system": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
    }