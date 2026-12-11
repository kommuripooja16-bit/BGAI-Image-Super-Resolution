from pathlib import Path
import argparse
import subprocess
import sys

SOURCE_DIR = Path(__file__).resolve().parents[1]

parser = argparse.ArgumentParser(
    description="Train BGAI x4 using the project training configuration."
)
parser.add_argument(
    "--project-dir",
    default="/content/gdrive/MyDrive/BGAI/BGAI",
    help="Path to the BasicSR-based BGAI project directory."
)
parser.add_argument(
    "--config",
    default=str(SOURCE_DIR / "configs" / "train_BGAI_x4_100epochs.yml"),
    help="Path to the training YAML configuration."
)
args = parser.parse_args()

project_dir = Path(args.project_dir).resolve()
config_file = Path(args.config).resolve()
upstream_train = project_dir / "train.py"

if not upstream_train.is_file():
    raise FileNotFoundError(f"Training entry point not found: {upstream_train}")

if not config_file.is_file():
    raise FileNotFoundError(f"Training configuration not found: {config_file}")

print(f"Project directory: {project_dir}")
print(f"Training config: {config_file}")

subprocess.run(
    [sys.executable, str(upstream_train), "-opt", str(config_file)],
    cwd=str(project_dir),
    check=True
)
