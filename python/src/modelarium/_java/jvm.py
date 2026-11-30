from __future__ import annotations

import os
from importlib import resources
from pathlib import Path
from typing import cast

JARS_DIR = resources.files("modelarium._java").joinpath("jars")


def bundled_jar_path() -> Path:
    """
    Returns the path to the JAR bundled inside this Python distribution.
    """
    candidates = [
        jar for jar in JARS_DIR.iterdir()
        if jar.name.startswith("modelarium-")
           and jar.name.endswith(".jar")
           and not jar.name.endswith(("-sources.jar", "-javadoc.jar"))
           and jar.is_file()
    ]

    if len(candidates) != 1:
        raise RuntimeError(f"Expected exactly one bundled Modelarium core JAR in {JARS_DIR}, found {candidates}")

    jar = candidates[0]

    if not isinstance(jar, Path):
        raise RuntimeError(f"Bundled JAR is not available as a filesystem path")
    return jar


def get_jar_path() -> Path:
    """
    Prefer an override env var, otherwise use bundled jar.
    """
    override = os.environ.get("MODELARIUM_JAR")
    if override:
        return Path(override).expanduser().resolve()
    return bundled_jar_path()


def get_classpath() -> list[Path]:
    """
    Return the core JAR and its bundled runtime dependencies.
    """
    core = get_jar_path().resolve()

    if not core.is_file():
        raise FileNotFoundError(f"Modelarium JAR does not exist at {core}")

    dependency_dir = JARS_DIR

    dependency_override = os.environ.get("MODELARIUM_DEPENDENCY_DIR")
    if dependency_override:
        dependency_dir = Path(dependency_override).expanduser().resolve()
        if not dependency_dir.is_dir():
            raise FileNotFoundError(f"Modelarium dependency directory does not exist at {dependency_dir}")

    dependencies: list[Path] = []

    if dependency_dir.is_dir():
        for jar in dependency_dir.iterdir():
            if not jar.is_file() or not jar.name.endswith(".jar"):
                continue

            if jar.name.startswith("modelarium-"):
                continue

            if not isinstance(jar, Path):
                raise RuntimeError(f"Dependency JAR is not available as a filesystem path")

            jar_path = jar.resolve()

            if jar_path != core:
                dependencies.append(jar_path)

    return [core, *sorted(dependencies, key=lambda jar: jar.name)]


def start_jvm() -> None:
    """
    Start JPype with all JARs required by Modelarium.
    """
    import jpype

    if not jpype.isJVMStarted():
        jpype.startJVM(classpath=[str(jar) for jar in get_classpath()])
