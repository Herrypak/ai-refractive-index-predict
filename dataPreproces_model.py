import pandas as pd
from mp_api.client import MPRester
from pymatgen.core import Composition

API_KEY = "P8uitYPBq6PICEOKA3ONdGF6a3cG63oh"

root = "C:/Users/computer/Downloads/aiProject"

propFields = [
    "material_id",
    "formula_pretty",
    "density",
    "is_metal",
    "band_gap",
    "energy_above_hull",
    "volume",
    "symmetry",
    "formation_energy_per_atom",
    "nsites",
    "n"
]

class dataPreproces:
    def __init__():
        return
    
    def getData():
        rows = []

        with MPRester(API_KEY) as mpr:

            docs = mpr.materials.summary.search(
                has_props=["dielectric"],
                is_stable=True,
                fields=propFields
            )

            for doc in docs:

                comp = Composition(doc.formula_pretty)

                composition_vector = (
                    comp.fractional_composition
                    .get_el_amt_dict()
                )

                if doc.n >= 6:
                    continue

                row = {
                    "density": doc.density,
                    "is_metal": int(doc.is_metal),
                    "band_gap": doc.band_gap,
                    "energy_above_hull": doc.energy_above_hull,
                    "volume": doc.volume,
                    "formation_energy_per_atom": doc.formation_energy_per_atom,
                    "nsites": doc.nsites,
                    "space_group": doc.symmetry.number,
                    "crystal_system": doc.symmetry.crystal_system.value,
                    "avg_atomic_weight": float(comp.weight) / comp.num_atoms,
                    "num_elements": len(comp.elements),
                    "n": doc.n,
                    "formula_pretty": doc.formula_pretty
                }

                row.update(composition_vector)

                rows.append(row)

        df = pd.DataFrame(rows)

        df = pd.get_dummies(
            df,
            columns=["crystal_system"],
            dtype=int
        )

        df = df.fillna(0)

        df.to_csv(
            f"{root}/data/processed/refractive_index_dataset.csv",
            index=False
        )

        return df