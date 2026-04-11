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

## What about virtual environments and pip?

You don't need them yet. The early lessons only use Python's standard library — no external packages. When we get to lessons that require `pip install`, we'll introduce virtual environments properly.

If you're curious, a virtual environment in Python is roughly equivalent to keeping your project's dependencies scoped (like `packages.config` or `PackageReference` in .NET) instead of installing everything globally.

## You're ready

Head to [01-variables-and-types](../01-variables-and-types/) and start the first lesson.
