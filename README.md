# Cross-Platform Python Wheel Building with GitHub Actions

This repository demonstrates how to build Python wheel files for multiple platforms (Windows, Linux, macOS) using GitHub Actions.

## Project Structure

```
sample-package/
├── .github/
│   └── workflows/
│       ├── build-wheels.yml              # Basic wheel building workflow
│       └── build-wheels-cibuildwheel.yml # Advanced workflow using cibuildwheel
├── sample_package/
│   ├── __init__.py
│   ├── calculator.py
│   └── utils.py
├── tests/
│   └── test_calculator.py
├── pyproject.toml
├── README.md
├── LICENSE
└── .gitignore
```

## Quick Start

### 1. Clone or Create Repository

```bash
# Create a new directory
mkdir sample-package
cd sample-package

# Initialize git repository
git init

# Add all files
git add .
git commit -m "Initial commit"
```

### 2. Set Up GitHub Repository

1. Create a new repository on GitHub
2. Link your local repository:
   ```bash
   git remote add origin https://github.com/yourusername/sample-package.git
   git branch -M main
   git push -u origin main
   ```

### 3. Trigger the Workflow

The GitHub Actions workflow will automatically trigger on:
- **Push to main branch**: Builds wheels for all platforms
- **Pull requests**: Tests the build process
- **Manual trigger**: Use the "Actions" tab → "Run workflow"
- **Tags**: Create a release by pushing a tag:
  ```bash
  git tag v0.1.0
  git push origin v0.1.0
  ```

### 4. Download Built Wheels

After the workflow completes:
1. Go to your repository's "Actions" tab
2. Click on the completed workflow run
3. Scroll down to "Artifacts"
4. Download the wheel files for your target platform

## Workflow Options

### Option 1: Basic Workflow (`build-wheels.yml`)

**Best for**: Simple pure-Python packages without compiled extensions

**Features**:
- Builds wheels for Windows, Linux, and macOS
- Supports Python 3.8-3.12
- Simple and easy to understand
- Tests wheels on each platform
- Automatically creates releases on tags

**When to use**: Your package is pure Python with no C extensions

### Option 2: cibuildwheel (`build-wheels-cibuildwheel.yml`)

**Best for**: Packages with C extensions or need maximum compatibility

**Features**:
- Builds manylinux/musllinux wheels (broader Linux compatibility)
- Handles complex build requirements
- Built-in testing
- Industry-standard tool used by numpy, scipy, etc.

**When to use**: 
- You have C extensions
- You need wheels for older Linux distributions
- You want maximum platform compatibility

## How It Works

### Basic Workflow Explanation

```yaml
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest, macos-latest]
    python-version: ['3.8', '3.9', '3.10', '3.11', '3.12']
```

This creates a **build matrix** that runs the job on every combination:
- 3 operating systems × 5 Python versions = 15 parallel builds

Each build:
1. **Checks out** your code
2. **Sets up** the specified Python version
3. **Installs** build tools (`pip`, `build`, `wheel`)
4. **Builds** the wheel using `python -m build --wheel`
5. **Uploads** the wheel as an artifact
6. **Tests** the wheel (optional but recommended)

### Understanding the Build Process

The `python -m build` command:
1. Reads `pyproject.toml` to understand your package
2. Creates a wheel file (`.whl`) containing your package
3. The wheel is named: `package_name-version-py3-none-any.whl`
   - `py3`: Python 3 compatible
   - `none`: No ABI requirements
   - `any`: Works on any platform (for pure Python)

### Platform-Specific Wheels

For packages with C extensions, wheel names differ:
- Linux: `package-0.1.0-cp311-cp311-manylinux_2_17_x86_64.whl`
- Windows: `package-0.1.0-cp311-cp311-win_amd64.whl`
- macOS: `package-0.1.0-cp311-cp311-macosx_10_9_x86_64.whl`

## Testing Locally

### Build Wheel Locally

```bash
# Install build tools
pip install build wheel

# Build the wheel
python -m build --wheel

# The wheel will be in the dist/ directory
ls dist/
```

### Install and Test Your Wheel

```bash
# Install the wheel
pip install dist/sample_package-0.1.0-py3-none-any.whl

# Test it
python -c "from sample_package import Calculator; print(Calculator.add(5, 3))"
```

### Test on Different Platforms

**Using Docker (for Linux testing on Windows/Mac)**:
```bash
docker run -it --rm -v $(pwd):/workspace python:3.11 bash
cd /workspace
pip install dist/*.whl
python -c "from sample_package import greet; print(greet('Docker'))"
```

## Verifying Cross-Platform Wheels

### Method 1: Check Wheel Metadata

```bash
# Unzip the wheel to inspect
unzip -l dist/sample_package-0.1.0-py3-none-any.whl

# Check with wheel tool
pip install wheel
wheel unpack dist/sample_package-0.1.0-py3-none-any.whl
```

### Method 2: Test in GitHub Actions

The workflow includes a `test-wheels` job that:
- Downloads the built wheel
- Installs it on each platform
- Runs a simple import test
- Verifies basic functionality

### Method 3: Virtual Machines or CI

For thorough testing:
- Use GitHub Actions (already configured)
- Or use virtual machines/containers for each target OS

## Common Pitfalls and Solutions

### Pitfall 1: Windows Line Endings

**Problem**: Git converts line endings, breaking scripts

**Solution**: Add `.gitattributes`:
```
* text=auto
*.py text eol=lf
*.sh text eol=lf
```

### Pitfall 2: Path Separators

**Problem**: Code uses Windows paths (`\`) that break on Linux

**Solution**: Always use `pathlib`:
```python
from pathlib import Path
config_path = Path(__file__).parent / "config.json"
```

### Pitfall 3: Platform-Specific Dependencies

**Problem**: Package works on Windows but fails on Linux

**Solution**: Test dependencies on all platforms:
```toml
[project]
dependencies = [
    "requests>=2.28.0",
    "typing-extensions>=4.0.0; python_version<'3.10'"
]
```

### Pitfall 4: Missing Build Dependencies

**Problem**: Workflow fails with "module not found"

**Solution**: Ensure `pyproject.toml` has correct build requirements:
```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"
```

### Pitfall 5: Artifacts Not Uploading

**Problem**: Can't find built wheels in artifacts

**Solution**: Check paths in workflow:
```yaml
- name: Upload wheels
  uses: actions/upload-artifact@v4
  with:
    name: wheels-${{ matrix.os }}-py${{ matrix.python-version }}
    path: dist/*.whl  # Make sure this matches where wheels are built
```

## Advanced Topics

### Building Wheels with C Extensions

If your package has C extensions, you need `cibuildwheel`:

1. Add a `setup.py` or configure in `pyproject.toml`:
```python
from setuptools import setup, Extension

setup(
    ext_modules=[
        Extension(
            "sample_package._native",
            ["sample_package/_native.c"],
        ),
    ],
)
```

2. Use the `build-wheels-cibuildwheel.yml` workflow

### Publishing to PyPI

Add a PyPI API token to your repository secrets:

1. Get token from https://pypi.org/manage/account/token/
2. Add to GitHub: Settings → Secrets → Actions → New repository secret
3. Name it `PYPI_API_TOKEN`
4. Push a tag to trigger release:
   ```bash
   git tag v0.1.0
   git push origin v0.1.0
   ```

### Customizing Build Matrix

Build only specific combinations:
```yaml
strategy:
  matrix:
    include:
      - os: ubuntu-latest
        python-version: '3.11'
      - os: windows-latest
        python-version: '3.11'
      - os: macos-latest
        python-version: '3.11'
```

## Troubleshooting

### Workflow Fails on Specific Platform

1. Check the workflow logs in GitHub Actions
2. Look for platform-specific errors
3. Test locally using Docker or VMs
4. Add debug steps:
   ```yaml
   - name: Debug info
     run: |
       python --version
       pip list
       ls -la dist/
   ```

### Wheels Don't Work on Target Platform

1. Check wheel name - ensure it matches target platform
2. Verify Python version compatibility
3. Check for compiled extensions
4. Test wheel installation:
   ```bash
   pip install --force-reinstall dist/your-wheel.whl -v
   ```

### Permission Issues

If you get permission errors:
```bash
# On Unix-like systems
chmod +x .github/workflows/build-wheels.yml
```

## Additional Resources

- [Python Packaging User Guide](https://packaging.python.org/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [cibuildwheel Documentation](https://cibuildwheel.readthedocs.io/)
- [PEP 517 - Build System](https://peps.python.org/pep-0517/)
- [PEP 518 - pyproject.toml](https://peps.python.org/pep-0518/)

## License

MIT License - feel free to use this template for your own projects!