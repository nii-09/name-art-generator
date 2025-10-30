import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import random

def generate_name_art(name="PAN yixi", output_path="output_art.png"):
    random.seed(sum(ord(c) for c in name))
    np.random.seed(sum(ord(c) for c in name))

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")

    colors = plt.cm.tab20(np.linspace(0, 1, len(name)))

    for i, char in enumerate(name):
        x = np.random.rand() * 10
        y = np.random.rand() * 10
        shape_type = random.choice(["circle", "square", "triangle"])
        color = colors[i % len(colors)]

        if shape_type == "circle":
            circle = plt.Circle((x, y), 0.3, color=color, alpha=0.6)
            ax.add_patch(circle)
        elif shape_type == "square":
            square = plt.Rectangle((x-0.4, y-0.4), 0.8, 0.8, color=color, alpha=0.5)
            ax.add_patch(square)
        else:
            triangle = plt.Polygon(
                [[x, y+0.4], [x-0.4, y-0.4], [x+0.4, y-0.4]], color=color, alpha=0.6
            )
            ax.add_patch(triangle)

    plt.title(f"Art generated from '{name}'", fontsize=14, color="#444")
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"✅ Artwork saved to {output_path}")

if __name__ == "__main__":
    user_input = input("Enter a name to generate art: ")
    generate_name_art(user_input.strip())
