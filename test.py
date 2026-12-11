from pathlib import Path
import argparse
import os
import subprocess
import sys

parser = argparse.ArgumentParser(description="Test trained BGAI x4 model.")
parser.add_argument(
    "--project-dir",
    default="/content/gdrive/MyDrive/BGAI/BGAI"
)
parser.add_argument(
    "--config",
    default="options/test/BGAI/test_BGAI_x4_20000_Set5_save.yml"
)
args = parser.parse_args()

project_dir = Path(args.project_dir).resolve()
config_path = Path(args.config)
if not config_path.is_absolute():
    config_path = project_dir / config_path

test_script = project_dir / "basicsr" / "test.py"

if not test_script.is_file():
    raise FileNotFoundError(f"Testing script not found: {test_script}")
if not config_path.is_file():
    raise FileNotFoundError(f"Testing config not found: {config_path}")

env = os.environ.copy()
env["PYTHONPATH"] = str(project_dir) + os.pathsep + env.get("PYTHONPATH", "")

subprocess.run(
    [sys.executable, str(test_script), "-opt", str(config_path)],
    cwd=str(project_dir),
    env=env,
    check=True
)
