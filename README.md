# My First Game 🎮

## Description
A simple Python-based game located in `main.py`. The game demonstrates basic gameplay mechanics and can be run directly with Python or packaged into a single Windows executable using PyInstaller.

---

## Download the project
Clone the repository and change into the project directory:

```bash
git clone https://github.com/EDaitsh/AI-python.git
cd AI-python
```

---

## Create a virtual environment
Create and activate a virtual environment (recommended):

- Create:

```bash
python -m venv .venv
```

- Activate (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

- Activate (CMD):

```cmd
.\.venv\Scripts\activate.bat
```

---

## Install requirements
Upgrade pip and install dependencies listed in `requirements.txt`:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Build an EXE and run
Package the game into a single executable using PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile main.py
```

If you already have a `main.spec` file and prefer to use it:

```bash
pyinstaller main.spec
```

After a successful build the executable will be in the `dist/` folder. Run it with:

```bash
# Windows
dist\main.exe
```

Or run the game directly with Python:

```bash
python main.py
```

---

## Notes & tips
- The repository includes a root `.gitignore` that excludes common items (virtual env, caches, build artifacts). If files were tracked before adding `.gitignore`, remove them from the index with:

```bash
git rm -r --cached .
git add .
git commit -m "Apply .gitignore"
```

- If your remote uses `main` but your local branch is `master`, either push the current branch with `git push -u origin master` or rename it to `main`:

```bash
git branch -m master main
git push -u origin main
```

---

If you want, I can:
- commit the new `README.md` for you, or
- run the build (`pyinstaller`) and test the generated executable.

Tell me which action you prefer. ✅