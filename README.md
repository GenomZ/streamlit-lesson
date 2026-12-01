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
| `slides_hub.html` | Slides for the follow-up module "Deploy from code" (same keys as `slides.html`) |
| `06_hugging_face_hub.ipynb` | Follow-up module: deploying to the Hugging Face Hub from Python, and to Streamlit Community Cloud through GitHub |
| `07_network_graphs.ipynb` | Follow-up module: an interactive network graph with pyvis, controlled by Streamlit widgets |
| `cheatsheet.md` | One-page reference for students to keep |
| `fake_data.py` | Creates the artificial sales data and the pretend model |
| `fake_network.py` | Creates the artificial network data for notebook 7: flavours, and how often two flavours are ordered together |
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

## Follow-up module: deploy from code (55 minutes)

`06_hugging_face_hub.ipynb` and `slides_hub.html` are a separate block. It is not part of the 3-hour schedule above; teach it as a second session or as an extension for a fast group. Students need to have finished notebook 4, so that `app.py` or `example_app.py` works.

| Start | Block | Minutes | Material |
|---|---|---|---|
| 0:00 | The Hub, and three homes for an app | 8 | `slides_hub.html` slides 1 to 7 |
| 0:08 | Log in and build the folder | 10 | Steps 0 to 3, slide 8 |
| 0:18 | Create, upload, watch it start | 7 | Steps 4 to 6, slides 9 and 10 |
| 0:25 | Update with one cell, and the exercise | 10 | Step 7, slide 11 |
| 0:35 | Data on the Hub | 5 | Step 8, slide 12 |
| 0:40 | Streamlit Community Cloud | 12 | Step 9, slides 13 and 14 |
| 0:52 | Wrap-up | 3 | slides 15 to 18 |

If you are short of time, stop after Step 8 (40 minutes) or skip Step 8; the two do not depend on each other.

Accounts: a free Hugging Face account for Steps 1 to 8, and a free GitHub account for Step 9. Ask students to create both before class.

What is different in this notebook:

- The cells are real Python that talks to Hugging Face with the `huggingface_hub` library. Only the `%%writefile` cells save files.
- Steps 1 to 8 deploy a **static Space**, which is free. The app runs in the visitor's browser with [stlite](https://github.com/whitphx/stlite), so the first load takes about half a minute. Students with a PRO account can set `SDK = "docker"` in Step 2 to get a Docker Space instead.
- Step 8 creates a small public dataset, `ice-cream-sales`, in each student's account.
- Step 9 deploys the same app to **Streamlit Community Cloud**, which is also free and runs the app on a server. The files go into a public GitHub repository, either by upload in the browser or with git, and the deployment itself is a few clicks at share.streamlit.io.
- The notebook creates three folders: `space_static`, `space_docker` and `streamlit_cloud`. All are in `.gitignore`.

## Follow-up module: network graphs (35 minutes)

`07_network_graphs.ipynb` is a second separate block, with no slides. It does not depend on notebooks 5 and 6. Students need notebooks 1 to 3: widgets, filtering a DataFrame, the sidebar and columns.

| Start | Block | Minutes | Material |
|---|---|---|---|
| 0:00 | Nodes and edges, and a look at the data | 5 | Introduction and Step 0 |
| 0:05 | A first network by hand | 5 | Step 1 |
| 0:10 | The network from two DataFrames | 6 | Step 2 |
| 0:16 | Colours and filters | 7 | Step 3 |
| 0:23 | Focus on one flavour | 6 | Step 4 |
| 0:29 | Exercise and recap | 6 | Your turn |

What is different in this notebook:

- The app is saved as `network_app.py`, not `app.py`, so the dashboard from the main lesson is not overwritten. Students stop the old app and run `streamlit run network_app.py`.
- [pyvis](https://pyvis.readthedocs.io) writes the network as an HTML page, and `st.iframe` shows that page inside the app. The page downloads its JavaScript library from the internet, so the browser must be online. Without internet, change `cdn_resources="remote"` to `"in_line"` in the code cells.
- `st.iframe` is a recent Streamlit function. The notebook was written and tested with Streamlit 1.67 and pyvis 0.3.2. On an older Streamlit without it, `streamlit.components.v1.html(html, height=585)` does the same job.
- Data comes from `fake_network.py`, not `fake_data.py`.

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
- **Check who can create which Space.** Since mid-2026 Hugging Face requires a paid PRO account to create a Docker Space; static Spaces are free ([Spaces overview](https://huggingface.co/docs/hub/spaces-overview)). The click path in `05_deploy.ipynb` uses a Docker Space, so students on free accounts cannot finish it. Notebook 6 has a free route. Try both with a free account before class.
- For notebook 6, deploy once yourself and click through the live app, including the *Download as CSV* button in the Data tab. The browser version of the dashboard was tested locally, but not on Hugging Face and not that button.
- Notebook 6 pins stlite to version 1.13.0 in `index.html`. If the page stops loading some day, look for a newer version at [github.com/whitphx/stlite](https://github.com/whitphx/stlite).
- Step 9 of notebook 6 was written from the Streamlit and GitHub documentation and not deployed. Walk through the click path once; both websites rename buttons now and then.
- When you hand the folder to students, leave out `.venv`, `__pycache__`, `app.py`, `network_app.py`, `space_static`, `space_docker` and `streamlit_cloud`.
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
| Notebook 6: `No module named 'huggingface_hub'` | The environment was set up before this module was added. Run `pip install -r requirements.txt` again and restart the kernel |
| Notebook 6: an error about a paid plan when creating the Space | The student set `SDK = "docker"` on a free account. Set it back to `"static"` and run from Step 2 |
| Notebook 7: `No module named 'pyvis'` | The environment was set up before this module was added. Run `pip install -r requirements.txt` again and restart the app |
| Notebook 7: a white box with no network in it | The browser cannot download the drawing library. Check the internet connection, or use `cdn_resources="in_line"` |
| Notebook 7: `AssertionError: non existent node` | An edge names a node that was not added. Add all nodes first, and filter the edges so both ends are still there |

## About the data

`fake_data.py` invents one year (2025) of daily ice cream sales for three shops. Sales follow a simple rule (warmer days and weekends sell more) plus random noise. The "model" is the same rule without the noise, so its predictions are good but not perfect. `load_forecast()` returns 30 days of predictions with an uncertainty range, and `predict_sales(...)` answers what-if questions. The random seed is fixed, so everyone sees the same numbers.
