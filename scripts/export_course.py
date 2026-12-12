"""Build a browser edition of the course, including its pure Python runtime package."""

import ast
from html import escape
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist"


def run(*command, cwd=ROOT):
    subprocess.run(command, cwd=cwd, check=True)


def title(path):
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.keyword) and node.arg == "app_title":
            return ast.literal_eval(node.value)
    raise ValueError(f"Missing lesson title in {path}")


def main():
    with tempfile.TemporaryDirectory(prefix="rl-export-") as directory:
        stage = Path(directory)
        output = stage / "site"
        project = stage / "runtime"
        shutil.copytree(
            ROOT / "src" / "rl_lesson",
            project / "rl_lesson",
            ignore=shutil.ignore_patterns("__pycache__"),
        )
        (project / "pyproject.toml").write_text("""[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "rl-lesson"
version = "0.1.0"
dependencies = ["numpy"]

[tool.setuptools.package-data]
rl_lesson = ["*.json"]
""")
        wheels = stage / "wheels"
        run("uv", "build", "--wheel", "--out-dir", str(wheels), cwd=project)
        wheel = next(wheels.glob("*.whl"))
        shutil.rmtree(project)
        links = []
        for lesson in sorted((ROOT / "lessons").glob("[0-9]*.py")):
            staged = stage / lesson.name
            staged.write_text(
                f'# /// script\n# requires-python = ">=3.12"\n'
                f'# dependencies = ["numpy", "rl-lesson @ file:./wheels/{wheel.name}"]\n'
                "# ///\n\n" + lesson.read_text()
            )
            destination = f"{lesson.stem}.html"
            run(
                "uv",
                "run",
                "--locked",
                "--no-sync",
                "marimo",
                "export",
                "html-wasm",
                str(staged),
                "--output",
                str(output / destination),
                "--mode",
                "run",
                "--force",
            )
            links.append(f'<li><a href="/{destination}">{escape(title(lesson))}</a></li>')
        html = (ROOT / "deploy" / "index.html").read_text()
        (output / "index.html").write_text(html.replace("<!-- LESSONS -->", "\n".join(links)))
        if OUTPUT.exists():
            shutil.rmtree(OUTPUT)
        shutil.copytree(output, OUTPUT)


if __name__ == "__main__":
    main()
