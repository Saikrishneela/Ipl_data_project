#Utility functions for IPL analysis.

import matplotlib.pyplot as plt

#Plot a stacked bar chart.
def plot_stacked_bar(data, x_labels, title, xlabel, ylabel, legend_title,save):
    fig, ax = plt.subplots(figsize=(12, 6))
    bottom_values = [0] * len(x_labels)

    for category, values in data.items():
        ax.bar(
            x_labels,
            values,
            label=category,
            bottom=bottom_values,
        )
        bottom_values = [bottom_values[i] + values[i] for i in range(len(x_labels))]

    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.legend(title=legend_title, bbox_to_anchor=(1.05, 1), loc="upper left")
    plt.tight_layout()
    plt.savefig(save)
    plt.show()

#Plot a simple bar chart.
def plot_bar(x, y, title, xlabel, ylabel,save):
    plt.figure(figsize=(10, 6))
    plt.bar(x, y, color="skyblue")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(save)
    plt.show()