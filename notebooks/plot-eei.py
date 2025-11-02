# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.18.1
#   kernelspec:
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

# %%
import os

import matplotlib.gridspec as gridspec
import matplotlib.pyplot as pl
import numpy as np
import pandas as pd

# %%
os.makedirs('../plots', exist_ok=True)

# %%
pl.style.use('../defaults.mplstyle')

# %%
df_eei = pd.read_csv('../data/earth_energy_imbalance.csv', index_col='time')

# %%
# ratio of ocean to total
nonocean = (
    df_eei.loc[2020.5, 'cryosphere'] +
    df_eei.loc[2020.5, 'land'] +
    df_eei.loc[2020.5, 'atmosphere']
)
ocean = (
    df_eei.loc[2020.5, 'ocean_2000-6000m'] +
    df_eei.loc[2020.5, 'ocean_700-2000m'] +
    df_eei.loc[2020.5, 'ocean_0-700m'] 
)
total = ocean+nonocean
ocean / total

# %%
fig = pl.figure(figsize = (9/2.54, 7/2.54))
gs = gridspec.GridSpec(1, 7, figure=fig)

ax1 = fig.add_subplot(gs[0, :-1])
ax2 = fig.add_subplot(gs[0, -1])

ax1.stackplot(
    np.arange(1971, 2021), 
    (
        df_eei.loc[1971.5:2020.5, 'ocean_2000-6000m'], 
        df_eei.loc[1971.5:2020.5, 'ocean_700-2000m'], 
        df_eei.loc[1971.5:2020.5, 'ocean_0-700m'],
        df_eei.loc[1971.5:2020.5, 'cryosphere'],
        df_eei.loc[1971.5:2020.5, 'land'],
        df_eei.loc[1971.5:2020.5, 'atmosphere'],
    ),
    colors=(
        '#000030',
        '#000080',
        '#0030ff',
        '#80e0ff',
        '#40c020',
        '#c0c030'
    ),
    labels = (
        'ocean 2000m-6000m',
        'ocean 700m-2000m',
        'ocean 0-700m',
        'cryosphere',
        'land',
        'atmosphere'
    )
);
ax1.legend()
ax1.set_xlim(1970, 2020)
ax1.set_ylim(-10, 500)
ax1.spines[["bottom"]].set_position(("data", 0))
ax1.set_ylabel('ZJ')

ax2.bar(0, ocean, color='#0010a8')
ax2.bar(
    0, 
    nonocean,
    bottom=df_eei.loc[2020.5, 'ocean_2000-6000m'] +  df_eei.loc[2020.5, 'ocean_700-2000m'] + df_eei.loc[2020.5, 'ocean_0-700m'],
    color='#d0a030'
)
ax2.bar(
    1, 
    total,
    color='#ffffd0',
)
ax2.text(
    0.03, 
    0.5 * ocean,
    'ocean uptake: 91%',
    color='#ffffff',
    ha='center',
    va='center',
    rotation=90
)
ax2.text(
    0.03, 
    ocean + 0.5 * nonocean,
    '9%',
    ha='center',
    va='center',
    rotation=90
)
ax2.text(
    1.03, 
    0.5 * total,
    'total Earth energy uptake',
    ha='center',
    va='center',
    rotation=90
)
ax2.set_ylim(-10, 500)
ax2.axis("off")

# pl.tight_layout(pad=1.01)
fig.subplots_adjust(left=0.12, bottom=0.05, right=1, top=0.98, wspace=0.1, hspace=0)
pl.savefig('../plots/eei_ohc.pdf')#, bbox_inches='tight')
pl.savefig('../plots/eei_ohc.png')#, bbox_inches='tight')

# %%

# %%
