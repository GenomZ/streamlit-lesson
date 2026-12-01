# Streamlit cheat sheet

Everything from the lesson on one page.

## Run an app

```
streamlit run app.py
```

Stop it with `Ctrl + C` in the terminal. Press `R` in the browser to rerun.

**The one rule:** the script runs from top to bottom every time something changes.

## Show

```python
import streamlit as st

st.title("Big title")
st.header("Section")
st.subheader("Smaller section")
st.write("Text, numbers, DataFrames, almost anything")
st.markdown("**Bold**, *italic*, [link](https://docs.streamlit.io)")
st.caption("Small grey text")

st.dataframe(df, hide_index=True)                 # interactive table
st.metric("Scoops sold", "384,391")               # one key number
st.metric("Predicted", 544, delta=120)            # with a green or red change
st.warning("Something to watch out for")          # also: st.info, st.success, st.error
```

## Ask (widgets return values)

```python
shop = st.selectbox("Shop", ["Beach", "Downtown", "Park"])      # one option
shops = st.multiselect("Shops", SHOPS, default=SHOPS)            # list of options
temperature = st.slider("Temperature (°C)", 0, 35, 22)           # a number
start, end = st.slider("Dates", min_value=d1, max_value=d2, value=(d1, d2))   # a range
show = st.toggle("Show the table")                                # True / False
price = st.number_input("Price", value=2.50, step=0.10)           # a number
name = st.text_input("Your name")                                 # a string

if st.button("Go"):                                               # True right after a click
    st.write("Clicked!")
```

Use the values with normal pandas:

```python
filtered = df[df["shop"].isin(shops) & (df["temperature"] >= temperature)]

if filtered.empty:
    st.warning("No data to show.")
    st.stop()          # nothing below this line runs
```

Two widgets with the same label need different keys: `st.selectbox("Shop", SHOPS, key="second_shop")`.

## Plot

```python
# Quick built-in charts
st.line_chart(df, x="date", y="sales", color="shop")
st.bar_chart(df, x="shop", y="sales")

# Interactive Plotly charts: build the figure, then show it
import plotly.express as px

fig = px.line(df, x="date", y="sales", color="shop", title="Sales per day")
st.plotly_chart(fig)

# Same pattern: px.bar, px.scatter, px.histogram, px.box, px.pie
```

Forecast with an uncertainty band:

```python
import plotly.graph_objects as go

fig = go.Figure()
fig.add_scatter(x=f["date"], y=f["upper"], line_width=0, showlegend=False)       # invisible top
fig.add_scatter(x=f["date"], y=f["lower"], line_width=0, fill="tonexty",         # fill up to it
                fillcolor="rgba(128, 128, 128, 0.25)", name="Uncertainty range")
fig.add_scatter(x=f["date"], y=f["predicted"], line_dash="dash", name="Forecast")
st.plotly_chart(fig)
```

## Arrange

```python
st.set_page_config(page_title="My dashboard", layout="wide")   # first Streamlit command

shops = st.sidebar.multiselect("Shops", SHOPS)     # anything with st.sidebar. goes to the side

col1, col2, col3 = st.columns(3)                    # side by side
col1.metric("Scoops sold", "384,391")
left, right = st.columns([1, 2])                    # right column twice as wide

tab1, tab2 = st.tabs(["Trends", "Data"])            # tabs
with tab1:
    st.plotly_chart(fig)

with st.expander("More detail"):                    # hidden until clicked
    st.write("...")
```

## Speed up

```python
@st.cache_data                 # runs once, then returns the remembered result
def get_data():
    return pd.read_csv("big_file.csv")

@st.cache_resource             # for things you load once: models, database connections
def get_model():
    return joblib.load("model.pkl")
```

## The what-if pattern

```python
temperature = st.slider("Temperature (°C)", 0, 35, 22)     # 1. widgets collect the inputs
prediction = model.predict([[temperature]])[0]             # 2. call the model
st.metric("Predicted sales", f"{prediction:,.0f}")         # 3. show the answer
```

## Draw a network

```python
from pyvis.network import Network

net = Network(height="560px", width="100%", cdn_resources="remote")   # "in_line" works offline

for row in nodes.itertuples():                       # all nodes first
    net.add_node(row.name, size=20, color="#257de0", title="Text on hover")
for row in edges.itertuples():                       # then the edges
    net.add_edge(row.a, row.b, width=3, title="Text on hover")

st.iframe(net.generate_html(), height=585)           # the network is a small web page
```

Filter the DataFrames with widgets **before** the loops. Clicks inside the network do not come back to Python.

## Share

| Where | How |
|---|---|
| Same Wi-Fi | send the **Network URL** that `streamlit run` prints |
| Hugging Face Spaces | new Space → Docker → Streamlit template; put your code in `src/streamlit_app.py`, your packages in `requirements.txt` |
| Streamlit Community Cloud | push to GitHub, then deploy at share.streamlit.io |

## Deploy from code

```python
from huggingface_hub import HfApi, login

login()                                    # once per computer
api = HfApi()
repo_id = api.whoami()["name"] + "/my-dashboard"

api.create_repo(repo_id, repo_type="space", space_sdk="static", exist_ok=True)   # once
api.upload_folder(repo_id=repo_id, repo_type="space", folder_path="space_static",
                  commit_message="What changed")                                 # every update

api.get_space_runtime(repo_id).stage       # "RUNNING" when it is online
api.space_info(repo_id).host               # the direct link
```

| Kind of Space | In `README.md` | Folder needs | Price |
|---|---|---|---|
| Static (runs in the browser) | `sdk: static` | `index.html` that loads stlite, your `.py` files | free |
| Docker (runs on a server) | `sdk: docker` | `Dockerfile`, `requirements.txt`, your `.py` files | PRO account |

Data works the same way: `repo_type="dataset"`, then `pd.read_csv("hf://datasets/USER/NAME/file.csv")`.

**Streamlit Community Cloud** (free, runs on a server): put `streamlit_app.py`, your other `.py` files and `requirements.txt` in a public GitHub repository. At share.streamlit.io click **Create app** and pick the repository, the branch and the file. Every change on GitHub updates the app. Secrets go into the app's settings; read them with `st.secrets["NAME"]`.

## More

- Documentation: https://docs.streamlit.io
- Hugging Face Hub from Python: https://huggingface.co/docs/huggingface_hub
- pyvis: https://pyvis.readthedocs.io
- All functions on one page: https://docs.streamlit.io/develop/quick-reference/cheat-sheet
- Example apps: https://streamlit.io/gallery
