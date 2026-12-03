import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def matplotlib_plot(filename="plot.png"):
    plt.plot([1, 2, 3, 4], [1, 4, 9, 16])
    plt.title("y = x^2")
    plt.savefig(filename)
    plt.close()
    return f"Графік збережено: {filename}"
