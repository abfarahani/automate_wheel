# Step-by-Step Setup Guide for Cross-Platform Wheel Building

## Prerequisites

Before you begin, ensure you have:
- Python 3.8 or higher installed
- Git installed
- A GitHub account
- Basic familiarity with command line/terminal

## Part 1: Local Setup and Testing

### Step 1: Create Project Directory

```bash
# Create and navigate to project directory
mkdir sample-package
cd sample-package
```

### Step 2: Set Up Directory Structure

Create the following structure:
```
sample-package/
├── .github/
│   └── workflows/
│       ├── build-wheels.yml
│       └── build-wheels-cibuildwheel.yml
├── sample_package/
│   ├── __init__.py
│   ├── calculator.py
│   └── utils.py
├── tests/
│   ├── __init__.py
│   ├── test_calculator.py
│   └── test_utils.py
├── pyproject.toml
├── README.md
├── LICENSE
├── MANIFEST.in
└── .gitignore
```

### Step 3: Copy All Files

Copy all the files from this project into your directory structure. Make sure:
- All `.py` files are in the correct folders
- The `.github/workflows/` directory contains both workflow files
- Configuration files (`pyproject.toml`, `.gitignore`, etc.) are in the root

### Step 4: Customize the Package

Edit `pyproject.toml` to customize your package:

```toml
[project]
name = "your-package-name"  # Change this to your desired package name
version = "0.1.0"
description = "Your package description"
authors = [
    {name = "Your Name", email = "your.email@example.com"}
]
```

Also update the URLs:
```toml
[project.urls]
Homepage = "https://github.com/yourusername/your-package-name"
Repository = "https://github.com/yourusername/your-package-name"
```

### Step 5: Test Locally

```bash
# Install development dependencies
pip install build wheel pytest

# Run tests
pytest tests/

# Build the wheel locally
python -m build --wheel

# Check the dist/ directory
ls -la dist/

# You should see a .whl file like:
# sample_package-0.1.0-py3-none-any.whl
```

### Step 6: Test the Local Wheel

```bash
# Create a virtual environment for testing
python -m venv test_env

# Activate it
# On Linux/Mac:
source test_env/bin/activate
# On Windows:
test_env\Scripts\activate

# Install the wheel
pip install dist/*.whl

# Test it
python -c "from sample_package import Calculator; print(Calculator.add(10, 5))"
python -c "from sample_package import greet; print(greet('World'))"

# Deactivate virtual environment
deactivate
```

## Part 2: GitHub Setup

### Step 7: Initialize Git Repository

```bash
# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Python package with cross-platform wheel building"
```

### Step 8: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `sample-package` (or your chosen name)
3. Description: "Python package with automated cross-platform wheel building"
4. Choose Public or Private
5. **Do NOT** initialize with README (we already have one)
6. Click "Create repository"

### Step 9: Connect Local to GitHub

```bash
# Add remote repository (replace with your URL)
git remote add origin https://github.com/yourusername/sample-package.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 10: Verify GitHub Actions Setup

1. Go to your repository on GitHub
2. Click the "Actions" tab
3. You should see the workflow appear (may need to wait a moment)
4. If it doesn't appear, check that the workflow files are in `.github/workflows/`

## Part 3: Building Wheels with GitHub Actions

### Step 11: Choose Your Workflow

You have two workflow options:

**Option A: Basic Workflow** (`build-wheels.yml`)
- Best for pure Python packages
- Simpler to understand and debug
- Builds for Windows, Linux, macOS

**Option B: cibuildwheel** (`build-wheels-cibuildwheel.yml`)
- Best for packages with C extensions
- More comprehensive platform support
- Industry standard for complex packages

For this tutorial, we'll use **Option A** (basic workflow).

### Step 12: Trigger the Workflow

#### Method 1: Manual Trigger (Recommended for testing)

1. Go to your repository on GitHub
2. Click "Actions" tab
3. Click "Build Python Wheels" in the left sidebar
4. Click "Run workflow" dropdown button
5. Click green "Run workflow" button
6. Watch the progress in real-time

#### Method 2: Push Trigger

```bash
# Make a small change (e.g., update README)
echo "\n## Latest Update" >> README.md

# Commit and push
git add README.md
git commit -m "Trigger workflow"
git push
```

#### Method 3: Tag-based Release

```bash
# Create a version tag
git tag v0.1.0

# Push the tag
git push origin v0.1.0

# This triggers the workflow AND creates a GitHub release
```

### Step 13: Monitor the Build

1. In the Actions tab, click on the running workflow
2. You'll see a matrix of jobs (one for each OS + Python version combination)
3. Click any job to see detailed logs
4. Wait for all jobs to complete (usually 5-15 minutes)

### Step 14: Download the Wheels

Once the workflow completes successfully:

1. Scroll down to the "Artifacts" section
2. You'll see artifacts like:
   - `wheels-ubuntu-latest-py3.11`
   - `wheels-windows-latest-py3.11`
   - `wheels-macos-latest-py3.11`
   - `source-distribution`
3. Click to download any artifact
4. Extract the ZIP file to get your wheel

## Part 4: Testing the Built Wheels

### Step 15: Test Windows Wheel (on Windows)

```powershell
# Download the windows wheel artifact and extract it

# Create a fresh virtual environment
python -m venv wheel_test
wheel_test\Scripts\activate

# Install the wheel
pip install sample_package-0.1.0-py3-none-any.whl

# Test it
python -c "from sample_package import Calculator, greet; print(Calculator.add(1, 2)); print(greet('Windows'))"

# Should output:
# 3
# Hello, Windows! Running on Windows
```

### Step 16: Test Linux Wheel (on Linux or using Docker)

#### Using Docker (works on any OS):

```bash
# Download the linux wheel artifact and extract it

# Run Ubuntu container
docker run -it --rm -v $(pwd):/workspace python:3.11-slim bash

# Inside container:
cd /workspace
pip install sample_package-0.1.0-py3-none-any.whl
python -c "from sample_package import greet; print(greet('Linux'))"

# Should output:
# Hello, Linux! Running on Linux
```

### Step 17: Test macOS Wheel (on macOS)

```bash
# Download the macOS wheel artifact and extract it

# Create virtual environment
python3 -m venv wheel_test
source wheel_test/bin/activate

# Install wheel
pip install sample_package-0.1.0-py3-none-any.whl

# Test
python -c "from sample_package import greet; print(greet('macOS'))"

# Should output:
# Hello, macOS! Running on Darwin
```

## Part 5: Creating Releases (Optional)

### Step 18: Automated Releases with Tags

The workflow is configured to automatically create GitHub releases when you push a tag:

```bash
# Create and push a tag
git tag v0.1.0
git push origin v0.1.0
```

This will:
1. Trigger the workflow
2. Build all wheels
3. Create a GitHub release
4. Attach all wheels to the release

### Step 19: View and Edit Release

1. Go to your repository
2. Click "Releases" in the right sidebar (or navigate to `/releases`)
3. Click on the release (e.g., "v0.1.0")
4. Download individual wheels or all at once
5. Edit release notes if desired

## Part 6: Publishing to PyPI (Optional)

### Step 20: Get PyPI API Token

1. Create account at https://pypi.org/account/register/
2. Verify your email
3. Go to https://pypi.org/manage/account/token/
4. Click "Add API token"
5. Token name: "GitHub Actions"
6. Scope: "Entire account" (for first package) or specific project
7. Copy the token (starts with `pypi-`)

### Step 21: Add Token to GitHub Secrets

1. Go to your repository on GitHub
2. Click "Settings" → "Secrets and variables" → "Actions"
3. Click "New repository secret"
4. Name: `PYPI_API_TOKEN`
5. Value: paste your token
6. Click "Add secret"

### Step 22: Enable PyPI Upload in Workflow

The workflow already includes PyPI upload code. If using `build-wheels-cibuildwheel.yml`, uncomment the upload-to-pypi job.

### Step 23: Publish to PyPI

```bash
# Create a version tag
git tag v0.1.0
git push origin v0.1.0

# The workflow will automatically:
# 1. Build wheels
# 2. Upload to PyPI
```

Your package will be available at: `https://pypi.org/project/your-package-name/`

Users can install it with:
```bash
pip install your-package-name
```

## Troubleshooting

### Issue 1: Workflow Doesn't Trigger

**Problem**: Pushed code but workflow didn't run

**Solutions**:
- Check that `.github/workflows/` directory exists
- Verify workflow file has `.yml` extension
- Check "Actions" tab is enabled in repo settings
- Look for errors in "Actions" tab

### Issue 2: Build Fails on Specific Platform

**Problem**: Ubuntu build succeeds but Windows fails

**Solutions**:
- Check the job logs in Actions tab
- Look for platform-specific code issues
- Verify all paths use `pathlib` or OS-agnostic methods
- Test locally on that platform if possible

### Issue 3: Import Error After Installing Wheel

**Problem**: `ModuleNotFoundError: No module named 'sample_package'`

**Solutions**:
- Check package structure in `pyproject.toml`
- Verify `__init__.py` exists in package directory
- Ensure package name matches import name
- Try reinstalling: `pip install --force-reinstall package.whl`

### Issue 4: Wheels Not in Artifacts

**Problem**: Workflow succeeds but no wheels to download

**Solutions**:
- Check the "Upload wheels" step succeeded
- Verify path in upload step matches build output
- Check artifact retention (default 30 days)
- Look at workflow logs for upload errors

### Issue 5: Permission Denied

**Problem**: Can't push to GitHub or create releases

**Solutions**:
- Check you have write access to repository
- Verify GITHUB_TOKEN has correct permissions
- For releases, ensure "Read and write permissions" are enabled in Settings → Actions → General

## Next Steps

### Customization Ideas

1. **Add More Tests**: Expand `tests/` directory with comprehensive tests
2. **Add Documentation**: Create Sphinx docs in `docs/` directory
3. **Add Code Quality Checks**: Include linters (flake8, black, mypy) in workflow
4. **Add Coverage Reports**: Use pytest-cov and upload to Codecov
5. **Support More Python Versions**: Add or remove versions in matrix
6. **Add Pre-commit Hooks**: Use pre-commit to run checks before committing

### Production Checklist

Before releasing to production:
- [ ] All tests passing on all platforms
- [ ] README is comprehensive
- [ ] License is appropriate
- [ ] Version number follows semantic versioning
- [ ] CHANGELOG.md documents changes
- [ ] Package tested on fresh environment
- [ ] Security scan completed (e.g., with `pip-audit`)
- [ ] Dependencies are pinned or have minimum versions

## Useful Commands Reference

```bash
# Local development
python -m build --wheel              # Build wheel
python -m build --sdist              # Build source distribution
python -m build                      # Build both
pip install -e .                     # Install in editable mode
pytest                               # Run tests
pytest --cov=sample_package          # Run tests with coverage

# Git operations
git tag v0.1.0                       # Create tag
git push origin v0.1.0               # Push tag
git tag -d v0.1.0                    # Delete local tag
git push origin :refs/tags/v0.1.0   # Delete remote tag

# Virtual environments
python -m venv venv                  # Create venv
source venv/bin/activate             # Activate (Linux/Mac)
venv\Scripts\activate                # Activate (Windows)
deactivate                           # Deactivate

# Package inspection
pip show sample-package              # Show package info
pip list                             # List installed packages
wheel unpack package.whl             # Unpack wheel to inspect
```

## Additional Resources

- [Python Packaging Guide](https://packaging.python.org/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [PyPI Publishing Guide](https://packaging.python.org/tutorials/packaging-projects/)
- [cibuildwheel Documentation](https://cibuildwheel.readthedocs.io/)

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review GitHub Actions logs for specific errors
3. Search for similar issues on Stack Overflow
4. Check the official documentation for the tools used

Good luck with your cross-platform Python package! 🎉