import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
from matplotlib import font_manager
import os

# ==========================================
# 1. Academic Style Setup
# ==========================================
FONT_PATH = 'TimesSimSunRegular.ttf'

try:
    if os.path.exists(FONT_PATH):
        prop = font_manager.FontProperties(fname=FONT_PATH)
        plt.rcParams['font.family'] = prop.get_name()
        font_manager.fontManager.addfont(FONT_PATH)
        plt.rcParams['font.sans-serif'] = [prop.get_name()]
    else:
        plt.rcParams['font.sans-serif'] = ['Times New Roman', 'Arial']
except Exception:
    pass

plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.bbox'] = 'tight'

# Top-tier journal grayscale palette
COLOR_PRIMARY = '#000000'
COLOR_SECONDARY = '#808080'
COLOR_GRID = '#E0E0E0'

# ==========================================
# 2. Data Ingestion & Preprocessing
# ==========================================
DATA_PATH = 'data.xlsx'

try:
    raw_data = pd.read_excel(DATA_PATH)
    agg_data = raw_data.pivot_table(
        index='X_firm', columns='Z_status', values='Y_count', aggfunc='sum', fill_value=0
    )
    
    sort_col = 'Y_cumulative'
    if sort_col in agg_data.columns:
        agg_data = agg_data.sort_values(by=sort_col, ascending=True)
    else:
        agg_data['total'] = agg_data.sum(axis=1)
        agg_data = agg_data.sort_values(by='total', ascending=True).drop(columns='total')
        
except FileNotFoundError:
    # Mock data generation for demonstration (simulating extreme outlier)
    entities = [f'Entity_{chr(65+i)}' for i in range(9)] + ['Entity_Omega']
    val_class_1 = list(np.random.randint(20, 150, 9)) + [2252] 
    val_class_2 = list(np.random.randint(5, 40, 9)) + [320]
    
    mock_dict = {'X_firm': entities, 'Class_1': val_class_1, 'Class_2': val_class_2}
    agg_data = pd.DataFrame(mock_dict).set_index('X_firm').sort_values(by='Class_1', ascending=True)

# ==========================================
# 3. Plotting Parameters Setup
# ==========================================
x_entities = agg_data.index.tolist()
z_categories = agg_data.columns.tolist()
y_positions = np.arange(len(x_entities))
bar_height = 0.35

styles = [{'color': COLOR_PRIMARY, 'label': z_categories[0]}, 
          {'color': COLOR_SECONDARY, 'label': z_categories[1] if len(z_categories) > 1 else ''}]

# ==========================================
# 4. Render Dual-Bar Chart
# ==========================================
fig, ax = plt.subplots(figsize=(10, 8))

font_prop = font_manager.FontProperties(fname=FONT_PATH) if os.path.exists(FONT_PATH) else None
font_kw = {'fontproperties': font_prop} if font_prop else {}

for i, category in enumerate(z_categories):
    style = styles[i % len(styles)]
    bars = ax.barh(
        y_positions + i * bar_height,
        agg_data[category],
        height=bar_height,
        label=category,
        color=style['color'],
        edgecolor='black',
        linewidth=0.8,
        zorder=3
    )
    
    # Value annotations
    for rect in bars:
        width = rect.get_width()
        if width > 0:
            ax.text(
                width, 
                rect.get_y() + rect.get_height() / 2.0,
                f' {int(width)}', 
                ha='left', va='center',
                fontsize=9,
                color=COLOR_PRIMARY,
                **font_kw
            )

# ==========================================
# 5. Non-Linear Scale Transformation
# ==========================================
def forward_map(x):
    """Map true data space to visual coordinate space."""
    return np.interp(x, [0, 400, 1200, 2400], [0, 400, 800, 1200])

def inverse_map(y):
    """Restore visual coordinate to true data space for interactions."""
    return np.interp(y, [0, 400, 800, 1200], [0, 400, 1200, 2400])

# Apply custom functional scale
ax.set_xscale('function', functions=(forward_map, inverse_map))

# Enforce tick positions (must include piecewise breakpoints)
custom_ticks = [0, 100, 200, 300, 400, 1200, 2400]
ax.set_xticks(custom_ticks)
ax.xaxis.set_major_formatter(ticker.ScalarFormatter())
ax.set_xlim(0, 2500) 

# ==========================================
# 6. Aesthetic Refinements
# ==========================================
# Y-axis
ax.set_yticks(y_positions + bar_height * (len(z_categories)-1) / 2)
ax.set_yticklabels(x_entities, fontsize=10.5, **font_kw)
ax.set_ylabel('Entity Identifier', fontsize=11, weight='bold', labelpad=10, **font_kw)

# X-axis
ax.set_xlabel('Count (Units) [Non-linear Scale]', fontsize=11, weight='bold', labelpad=10, **font_kw)
ax.tick_params(axis='x', labelsize=10)

# Grid & Spines
ax.grid(axis='x', linestyle='--', color=COLOR_GRID, alpha=0.7, zorder=0)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_linewidth(1)
ax.spines['bottom'].set_linewidth(1)

# Legend
ax.legend(loc='lower right', frameon=False, fontsize=10.5, prop=font_prop)

# ==========================================
# 7. Export
# ==========================================
plt.tight_layout()
plt.savefig('Fig_Distribution_NonLinear.svg', format='svg')
plt.savefig('Fig_Distribution_NonLinear.png', format='png', dpi=300)
