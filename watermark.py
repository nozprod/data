import matplotlib.pyplot as plt


def add_watermark(text="github.com/PatMyron/data"):
    plt.gcf().text(
        0.99,
        0.01,
        text,
        ha="right",
        va="bottom",
        fontsize=8,
        color="0.35",
        alpha=0.5,
    )
