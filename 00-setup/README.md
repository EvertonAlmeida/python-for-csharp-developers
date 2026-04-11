# Setup — Start Here

Before diving into the lessons, make sure you can run Python on your machine. This takes about 5 minutes.

Python 3.10+ is all you need — no frameworks, no package managers, no virtual environments yet. We'll add those when the lessons require them.

## Install Python

### macOS

The easiest way is via [Homebrew](https://brew.sh):

```bash
brew install python
```

Alternatively, download the official installer from [python.org](https://www.python.org/downloads/).

### Windows

Download the installer from [python.org](https://www.python.org/downloads/) and run it. **Important:** on the first screen, check the box that says **"Add Python to PATH"** before clicking Install. Without this, you won't be able to run `python` from the terminal.

If you use [winget](https://learn.microsoft.com/windows/package-manager/winget/):

```powershell
winget install Python.Python.3.12
```

### Linux

Most distributions already have Python installed. If not:

```bash
# Debian / Ubuntu
sudo apt install python3

# Fedora
sudo dnf install python3

# Arch
sudo pacman -S python
```

## Verify the installation

Open a terminal and run:

```bash
python3 --version
```

You should see something like `Python 3.12.1`. Any version 3.10 or higher works for this repo.

On Windows, the command might be `python` instead of `python3`:

```powershell
python --version
```

## Run a Python file

Clone this repo and try running the first lesson's starter file:

```bash
git clone https://github.com/EvertonAlmeida/python-for-csharp-developers.git
cd python-for-csharp-developers
python3 01-variables-and-types/practice.py
```

Nothing will happen yet — that file is just stubs. But if it runs without errors, you're ready to start.

## Recommended editor

[**VS Code**](https://code.visualstudio.com/) with the official [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) is the easiest setup:

1. Install VS Code
2. Open the extensions panel (`Cmd+Shift+X` / `Ctrl+Shift+X`)
3. Search for "Python" and install the one by Microsoft
4. Open this repo folder in VS Code

The extension gives you IntelliSense, inline type checking, debugging, and one-click script running — all the things a .NET developer expects from an editor.

If you prefer something closer to Visual Studio, [**PyCharm Community Edition**](https://www.jetbrains.com/pycharm/download/) is free and more full-featured.

## Virtual environments and pytest (optional, recommended)

Starting with lesson 02, each lesson includes pytest-based tests that verify your exercise implementations. To run them, you'll need pytest installed — and the right way to do that in Python is inside a **virtual environment**.

A virtual environment keeps a project's dependencies scoped to the project itself, instead of installing them globally on your machine. It's roughly the equivalent of `PackageReference` in .NET or `node_modules` in Node.js.

### One-time setup (from the repo root)

```bash
# Create a virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows

# Install pytest
pip install -r requirements.txt
```

Your terminal prompt should now show `(.venv)` at the start — that means you're inside the environment.

### Run the tests

```bash
cd 02-functions
pytest
```

You should see a bunch of failing tests at first. That's the point — the tests verify the exercise functions, which haven't been implemented yet. Once you fill in `solution.py` (see the lesson for details), tests will start going green.

### When you're done

```bash
deactivate
```

This exits the virtual environment. The `.venv/` folder stays on disk; next time you just re-activate it.

## You're ready

Head to [01-variables-and-types](../01-variables-and-types/) and start the first lesson.
