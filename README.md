# Team Availability Tracker

A responsive Flask and SQLite dashboard for managing team availability.

## Features
- Seven sample team members saved in SQLite.
- `GET /members` returns members and the available count.
- `PATCH /members/<id>` updates a member's availability.
- Green cards mean available; grey cards mean unavailable.
- The UI changes only after the server confirms an update. Failed requests restore the old toggle and show an error.
- State persists after refresh/restart; mobile-friendly single-column layout.

## Requirements
Python 3.10+ and pip.

## Setup (Windows PowerShell)
```powershell
cd Team_Availability_Tracker
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If activation is blocked, use ` .\\.venv\\Scripts\\python.exe app.py` to run without activating.

## Run
```powershell
python app.py
```
Open http://127.0.0.1:5000

## API
- `GET /members`
- `PATCH /members/1` with JSON body `{"available": false}`

## Tests
```powershell
python -m unittest discover -s tests -v
```

## Screenshots for GitHub
1. Run the app and capture the dashboard in a desktop browser.
2. Save it as `screenshots/desktop.png`.
3. Use browser Developer Tools device emulation at a phone width (around 390px) and capture `screenshots/mobile.png`.
4. Add both screenshots to your repository. Create the `screenshots` folder if needed.

## GitHub submission
Create a **public** repository named `Team_Availability_Tracker`, then run from this project folder (replace the username):
```powershell
git init
git add .
git commit -m "Build Team Availability Tracker"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/Team_Availability_Tracker.git
git push -u origin main
```
The app creates `team.db` and sample members automatically. Do not commit `.venv` or `team.db`.
