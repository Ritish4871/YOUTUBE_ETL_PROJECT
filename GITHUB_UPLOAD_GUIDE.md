# Upload this project to GitHub

## Upload using the GitHub website

1. Extract `MediaPulse-YouTube-ETL.zip` on your computer.
2. Sign in to GitHub and click **New repository**.
3. Name it `MediaPulse-YouTube-ETL` and choose **Public**.
4. Create the repository. Do not initialize it with another README because this folder already contains one.
5. Open the new empty repository and choose **Add file → Upload files**.
6. Open the extracted `MediaPulse-YouTube-ETL` folder on your computer. Select its contents (`README.md`, `src`, `data`, `sql`, `tests`, and the other project files) and drag them into GitHub's upload area. Upload the contents, not the ZIP file itself.
7. Enter a commit message such as `Add MediaPulse ETL learning project` and click **Commit changes**.
8. Open the repository page and check that `README.md` is displayed.

## Upload using Git (alternative)

Open a terminal inside the extracted project folder and run:

```bash
git init
git add .
git commit -m "Add MediaPulse ETL learning project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/MediaPulse-YouTube-ETL.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username. Git may ask you to authenticate through your browser.

## Before sharing

- Run `run_project.bat` or `python src/pipeline.py` and make sure it completes on your computer.
- Read the README and interview guide so you can explain the code accurately.
- Keep the synthetic-data note visible. Do not describe the sample as real YouTube or Nielsen data.
- Do not claim features or technologies that you have not personally implemented and tested.
