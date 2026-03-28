import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from io import BytesIO
from typing import Dict, List
from config import CHART_STYLE, CHART_FIGSIZE, CHART_DPI


def create_bar_chart(data: Dict[str, float]) -> BytesIO:
    plt.style.use(CHART_STYLE)
    
    labels = list(data.keys())
    values = list(data.values())
    
    fig, ax = plt.subplots(figsize=CHART_FIGSIZE)
    bars = ax.barh(labels, values, color=['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6'][:len(labels)])
    
    for bar, value in zip(bars, values):
        ax.text(bar.get_width() + max(values) * 0.01, bar.get_y() + bar.get_height()/2, 
                f'{value:.1f}', va='center', fontsize=10)
    
    ax.set_xlabel('Value')
    ax.set_title('Bar Chart')
    ax.set_xlim(0, max(values) * 1.15)
    
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=CHART_DPI)
    buffer.seek(0)
    plt.close()
    
    return buffer


def create_pie_chart(data: Dict[str, float]) -> BytesIO:
    plt.style.use(CHART_STYLE)
    
    labels = list(data.keys())
    values = list(data.values())
    colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6', '#1abc9c', '#34495e'][:len(labels)]
    
    fig, ax = plt.subplots(figsize=CHART_FIGSIZE)
    wedges, texts, autotexts = ax.pie(values, labels=labels, autopct='%1.1f%%', 
                                        colors=colors, startangle=90)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax.set_title('Pie Chart')
    
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=CHART_DPI)
    buffer.seek(0)
    plt.close()
    
    return buffer


def create_ascii_bar(data: Dict[str, float], width: int = 40) -> str:
    if not data:
        return "No data"
    
    max_label_len = max(len(str(k)) for k in data.keys())
    max_value = max(data.values())
    
    lines = []
    for label, value in data.items():
        bar_len = int((value / max_value) * (width - max_label_len - 10)) if max_value > 0 else 0
        bar = "█" * bar_len
        lines.append(f"{str(label).ljust(max_label_len)} |{bar} {value:.1f}")
    
    return "\n".join(lines)
