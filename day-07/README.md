# Day 7: Data quality checks

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day7.png)

> How: open Day 7 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day7.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Not null, unique, in range, points to a real row
- Run checks every time, report every failure
- AI trained on bad data gives bad answers

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-data-eng-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-data-eng-ai.git` (first time only), then `%cd cbc-internship-data-eng-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-07` (it is fine if it is already there).
3. Make the file `day-07/quality.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-07/quality.py`. Colab: start a new cell with the line `%%writefile day-07/quality.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-07/quality.py`. Colab: `!python day-07/quality.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day7.png`.
6. For each FAIL, write which day of your pipeline handles it.
7. Finish `day-07/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day7.png` and add the line `![output](output_day7.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 7: Data quality checks"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-data-eng-ai/tree/main/day-07 and check your files are there. Copy that address, paste it in the Day 7 box below and press Send. Day 8 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-data-eng-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Run 6 quality checks on the raw data of your practice shop and list what the pipeline must handle.

## Run
```
python day-07/quality.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
