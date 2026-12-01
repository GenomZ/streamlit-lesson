# Streamlit for Data Scientists: a 3-hour hands-on lesson

Students go from an empty file to a deployed, interactive dashboard with charts, filters and model predictions. Everything uses artificial data and a pretend model, so the lesson stays about Streamlit.

## What is in this folder

| File | What it is |
|---|---|
| `slides.html` | The slides. Open in a browser; arrow keys to move, `F` for full screen, `Ctrl+P` to save as PDF |
| `example_app.py` | The finished dashboard, to demo at the start: `streamlit run example_app.py` |
| `01_first_app.ipynb` | Text, tables, key numbers, and the rerun rule |
| `02_widgets.ipynb` | Dropdown, multi-select, slider, toggle; filtering data |
| `03_charts_and_layout.ipynb` | Built-in charts, Plotly, sidebar, columns, tabs |
| `04_predictions_and_caching.ipynb` | Forecast chart, what-if tool, `@st.cache_data` |
| `05_deploy.ipynb` | Sharing on the local network and on Hugging Face Spaces |
| `cheatsheet.md` | One-page reference for students to keep |
| `fake_data.py` | Creates the artificial sales data and the pretend model |
| `requirements.txt` | Packages to install |
| `.streamlit/config.toml` | Makes the app refresh by itself when `app.py` is saved |

## Schedule

| Start | Block | Minutes | Material |
|---|---|---|---|
| 0:00 | Introduction and live demo | 20 | `slides.html` slides 1 to 8, `example_app.py` |
| 0:20 | Setup check | 10 | Step 0 of notebook 1 |
| 0:30 | Notebook 1 · First app | 25 | slide 9 |
| 0:55 | Notebook 2 · Widgets | 30 | slide 10 |
| 1:25 | Break | 10 | |
| 1:35 | Notebook 3 · Charts and layout | 35 | slide 11 |
| 2:10 | Notebook 4 · Model predictions and caching | 25 | slide 12 |
| 2:35 | Notebook 5 · Share your app | 20 | slide 13 |
| 2:55 | Wrap-up | 5 | slides 14 and 15 |

Each notebook ends with a short "Your turn" exercise with a hidden solution. If you run short of time, skip the exercise in notebook 4 first; nothing later depends on it.

## Setup (students, before or at the start of class)

Needs Python 3.10 or newer.

```
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

Then open this folder in VS Code, or start JupyterLab from the same terminal:

```
jupyter lab
```

For the last block every student needs a free account at https://huggingface.co. Ask them to create it before class; confirming the email address can take a few minutes.

## How the notebooks work

A Streamlit app is a `.py` file, so the notebooks do not run the app code directly. Every step is a cell that starts with `%%writefile app.py`: running it saves the cell as `app.py`.

Students start the app **once** in a terminal opened in this folder:

```
streamlit run app.py
```

and leave it running. From then on, each time they run a cell the browser tab refreshes by itself. Ask them to place the notebook and the browser side by side.

Every cell contains the complete app, with the changed lines marked `# NEW`. A student who falls behind or breaks something can run the next cell and is back in sync.

## Suggested flow for the introduction (20 minutes)

1. Slides 1 to 4: what Streamlit is and why it matters for data scientists.
2. Slide 5, then switch to the live demo: `streamlit run example_app.py`. Move the filters, open each tab, play with the what-if sliders. Tell them: "you will have built this in three hours".
3. Slide 6: the rerun rule. It is the only concept they need; come back to it whenever something confuses them.
4. Slides 7 and 8: the notebook/terminal/browser workflow and the five building blocks.

During the hands-on blocks, keep the matching notebook slide (9 to 13) on the projector.

## Before you teach

- Run all five notebooks once yourself, including the deployment. The Hugging Face website changes now and then; check that the click path in `05_deploy.ipynb` still matches what you see. It was written for the Docker-based Streamlit template (app in `src/streamlit_app.py`, port 8501).
- When you hand the folder to students, leave out `.venv`, `__pycache__` and `app.py`.
- The slides load their fonts from Google Fonts. Without internet they fall back to Arial and still work.

## Common problems

| Symptom | Fix |
|---|---|
| `streamlit: command not found` | The virtual environment is not active in that terminal. Activate it, or use `python -m streamlit run app.py` |
| `ModuleNotFoundError: No module named 'fake_data'` | The terminal is not in the lesson folder. `cd` into it and start again |
| The browser does not update after running a cell | Check that the cell printed `Overwriting app.py`, and that the terminal is still running. Press `R` in the browser |
| `Port 8501 is already in use` | An old app is still running. Streamlit picks the next port (8502) by itself; use the address the terminal prints |
| The notebook cannot find `streamlit` but the terminal can | The notebook uses a different Python. Select the `.venv` kernel |
| A red error box in the app | Read the last line of the message; it is a normal Python error. Running the next notebook cell always restores a working app |

## About the data

`fake_data.py` invents one year (2025) of daily ice cream sales for three shops. Sales follow a simple rule (warmer days and weekends sell more) plus random noise. The "model" is the same rule without the noise, so its predictions are good but not perfect. `load_forecast()` returns 30 days of predictions with an uncertainty range, and `predict_sales(...)` answers what-if questions. The random seed is fixed, so everyone sees the same numbers.
