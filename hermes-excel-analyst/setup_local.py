"""Prepare a fresh local Hermes Excel Analyst installation. Python 3.9+."""
import argparse
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess
import time

ROOT = Path(__file__).resolve().parent


def prepare():
    """Keep an existing local configuration, sample and credentials intact."""
    home = ROOT / "runtime" / "hermes"
    for folder in (home, ROOT / "workspace/input", ROOT / "workspace/output"):
        folder.mkdir(parents=True, exist_ok=True)
    profile = ROOT / "profile"
    for src in profile.rglob("*"):
        if src.is_file() and src.name in {"config.yaml", "SOUL.md", "SKILL.md"}:
            dest = home / src.relative_to(profile)
            if not dest.exists():
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dest)
    sample = ROOT / "workspace/input/sales.xlsx"
    if not sample.exists():
        shutil.copyfile(ROOT / "examples/sales.xlsx", sample)
    env = ROOT / ".env"
    if not env.exists():
        fd = os.open(env, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="ascii") as f:
            f.write("HERMES_EXCEL_TOKEN=" + secrets.token_hex(32) + "\n")
    print("Prepared local profile, example workbook and workspace.")


def docker(*args, capture=False):
    result = subprocess.run(["docker", *args], cwd=ROOT, check=True,
                            text=True, stdout=subprocess.PIPE if capture else None)
    return result.stdout.strip() if capture else None


def download():
    # Read resolved image references without printing the service environment.
    conf = json.loads(docker("compose", "config", "--format", "json", capture=True))
    services = conf["services"]
    volume = conf["volumes"]["ollama-data"]["name"]
    image = services["ollama"]["image"]
    docker("pull", services["hermes"]["image"])
    docker("pull", image)
    docker("compose", "build", "excel-mcp")
    docker("volume", "create", volume)
    # The temporary downloader sees only the model volume. No workbooks or profile.
    cid = docker("run", "--rm", "-d", "-v", volume + ":/root/.ollama",
                 image, "serve", capture=True)
    try:
        for _ in range(45):
            ready = subprocess.run(["docker", "exec", cid, "ollama", "list"],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if ready.returncode == 0:
                break
            time.sleep(1)
        else:
            raise SystemExit("Ollama did not start within 45 seconds.")
        docker("exec", cid, "ollama", "pull", "qwen3.5:9b")
    finally:
        docker("stop", cid)
    print("Dependencies prepared. Run docker compose up -d")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true",
                        help="Download images and model, and build Excel MCP with Docker.")
    args = parser.parse_args()
    prepare()
    if args.download:
        if not shutil.which("docker"):
            raise SystemExit("Install and start Docker Desktop first.")
        download()
