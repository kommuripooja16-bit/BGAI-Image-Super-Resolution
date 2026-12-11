
import os
import argparse
import matplotlib.pyplot as plt
from PIL import Image

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--lr", required=True)
    parser.add_argument("--sr", required=True)
    parser.add_argument("--hr", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    names = ["baby", "bird", "butterfly", "head", "woman"]

    fig, axes = plt.subplots(5, 3, figsize=(12, 18))

    for i, name in enumerate(names):
        paths = [
            os.path.join(args.lr, name + ".png"),
            os.path.join(args.sr, name + "_BGAI_Set5_Recovered.png"),
            os.path.join(args.hr, name + ".png")
        ]

        for j, path in enumerate(paths):
            if not os.path.isfile(path):
                raise FileNotFoundError(f"Image not found: {path}")

            axes[i, j].imshow(Image.open(path))
            axes[i, j].axis("off")

        axes[i, 0].set_ylabel(name, fontsize=12)

    for j, title in enumerate(["LR Input (×4)", "BGAI Super-Resolved", "HR Ground Truth"]):
        axes[0, j].set_title(title, fontsize=12)

    plt.tight_layout()

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    plt.savefig(args.output, dpi=300, bbox_inches="tight")
    plt.close()

    print("Comparison saved:", args.output)

if __name__ == "__main__":
    main()
