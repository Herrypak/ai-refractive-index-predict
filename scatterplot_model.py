# 쳇지피티 바이브 코딩

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

root = "C:/Users/computer/Downloads/aiProject"
dataBasePath = f"{root}/data"

data = pd.read_csv(
    f"{dataBasePath}/processed/refractive_index_dataset.csv",
    encoding="utf-8"
)

crystal_cols = [
    "crystal_system_Cubic",
    "crystal_system_Hexagonal",
    "crystal_system_Monoclinic",
    "crystal_system_Orthorhombic",
    "crystal_system_Tetragonal",
    "crystal_system_Triclinic",
    "crystal_system_Trigonal"
]

data["crystal_system"] = (
    data[crystal_cols]
    .idxmax(axis=1)
    .str.replace("crystal_system_", "", regex=False)
)

features = [
    "density",
    "band_gap",
    "volume",
    "formation_energy_per_atom",
    "nsites",
    "crystal_system"
]

current = 0

fig, ax = plt.subplots(figsize=(8, 6))

def draw():
    ax.clear()

    feature = features[current]

    if feature == "crystal_system":

        categories = sorted(data["crystal_system"].unique())
        mapping = {name: i for i, name in enumerate(categories)}

        x = data["crystal_system"].map(mapping)
        x = x + np.random.uniform(-0.15, 0.15, len(x))

        ax.scatter(
            x,
            data["n"],
            s=5
        )

        ax.set_xticks(range(len(categories)))
        ax.set_xticklabels(categories, rotation=30)

    else:

        ax.scatter(
            data[feature],
            data["n"],
            s=2
        )

        ax.set_xlabel(feature)

    ax.set_ylabel("Refractive Index")
    ax.set_title(f"{current + 1}/{len(features)} : {feature}")

    ax.grid(True)

    fig.canvas.draw_idle()


def on_key(event):
    global current

    if event.key == "right":
        current = (current + 1) % len(features)
        draw()

    elif event.key == "left":
        current = (current - 1) % len(features)
        draw()


fig.canvas.mpl_connect("key_press_event", on_key)

draw()

class scatterplot:
    def __init__(self,root):
        self.root = root

    def show():
        plt.show()