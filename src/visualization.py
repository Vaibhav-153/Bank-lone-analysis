"""Reusable visualization helpers for the bank loan analysis project."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.ticker import StrMethodFormatter

sns.set_theme(style="whitegrid")


def _validate_plot_data(data: pd.DataFrame) -> tuple[str, str]:
    """Return category and value columns after validating plotting input."""
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Plotting functions expect a pandas DataFrame.")
    if data.shape[1] < 2:
        raise ValueError("Plotting data must contain at least two columns.")
    if data.empty:
        raise ValueError("Plotting data is empty.")

    return data.columns[0], data.columns[1]


def _save_figure(fig: plt.Figure, save_path: str | Path) -> Path:
    """Save a matplotlib figure and return the output path."""
    output_path = Path(save_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return output_path


def _needs_rotation(labels: pd.Series) -> bool:
    """Return whether x-axis labels need rotation for readability."""
    string_labels = labels.astype(str)
    return len(string_labels) > 6 or string_labels.map(len).max() > 10


def _style_axes(
    ax: plt.Axes,
    title: str,
    xlabel: str,
    ylabel: str,
    labels: pd.Series,
) -> None:
    """Apply shared styling to bar charts."""
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.tick_params(axis="x", rotation=45 if _needs_rotation(labels) else 0)


def plot_bar(
    data: pd.DataFrame,
    title: str,
    xlabel: str,
    ylabel: str,
    save_path: str | Path,
) -> Path:
    """Create and save a bar chart from a two-column DataFrame."""
    category_column, value_column = _validate_plot_data(data)

    fig, ax = plt.subplots(figsize=(12, 6))
    sns.barplot(
        data=data,
        x=category_column,
        y=value_column,
        hue=category_column,
        dodge=False,
        palette="Blues_d",
        legend=False,
        ax=ax,
    )
    _style_axes(ax, title, xlabel, ylabel, data[category_column])
    return _save_figure(fig, save_path)


def plot_pie(data: pd.DataFrame, title: str, save_path: str | Path) -> Path:
    """Create and save a pie chart from a two-column DataFrame."""
    category_column, value_column = _validate_plot_data(data)
    colors = sns.color_palette("Blues", n_colors=max(len(data), 3))

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(
        data[value_column],
        labels=data[category_column],
        autopct="%1.1f%%",
        startangle=90,
        colors=colors,
        wedgeprops={"edgecolor": "white"},
        textprops={"fontsize": 10},
    )
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.axis("equal")
    return _save_figure(fig, save_path)
