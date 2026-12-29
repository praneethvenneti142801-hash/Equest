# EcoQuest — Python Web Application

**Problem Statement:** SIH25009  
**Tagline:** Learn, Play, Save Earth

## Run locally on Windows

1. Install Python 3.10 or newer.
2. Download this repository and extract it (or use GitHub's **Code → Download ZIP**).
3. Double-click `START_ECOQUEST.bat`.
4. EcoQuest opens automatically in your default browser.
5. Keep the terminal window open while using the website. Press `Ctrl+C` to stop it.

You can also start it from a terminal with:

```bash
python EcoQuest.py
```

## Project implementation

`EcoQuest.py` is the Python entry point. It starts a local web server using Python's standard library and serves the EcoQuest interface. The original HTML, CSS, and JavaScript are embedded in the Python file so the existing layout, interactions, quizzes, and dashboard are retained. No `pip install` step is required.

The frontend loads Tailwind CSS, fonts, and icons from external CDNs, so an internet connection is needed for those assets.

## Important hosting note

Uploading Python source to GitHub stores the code; opening the repository URL does not run the app. GitHub Pages does not execute Python server programs. For a public live website, deploy `EcoQuest.py` on a Python-capable hosting service. The one-click `.bat` launcher is for Windows computers with Python installed.
