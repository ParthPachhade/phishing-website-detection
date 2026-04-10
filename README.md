# Phishing Website Detection (Flask)

This project is a Flask web app that predicts whether a submitted URL is phishing or safe.

## Project Structure

- `app.py`: Flask app entry point.
- `templates/index.html`: Frontend template.
- `vectorizer.pkl`: Saved vectorizer.
- `phishing.pkl`: Saved classification model.
- `Dataset/phishing_site_urls.csv`: Training dataset.

## Run Locally

1. Create a virtual environment:
   ```powershell
   python -m venv .venv
   ```
2. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Run the app:
   ```powershell
   python app.py
   ```
5. Open:
   - `http://127.0.0.1:5000`

## Publish To GitHub

Run these commands in this folder after installing Git:

```powershell
git init
git add .
git commit -m "Initial commit: phishing detection Flask app"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```

## Notes

- The app uses `PORT` automatically if it is set by a hosting platform.
- Do not commit `env/` or `.venv/`; they are ignored in `.gitignore`.
