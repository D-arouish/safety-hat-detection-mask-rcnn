"""Package configuration for the bundled Mask R-CNN implementation."""

from pathlib import Path

from setuptools import find_packages, setup


ROOT = Path(__file__).parent


def read_requirements():
    """Return installable entries from requirements.txt."""
    return [
        line.strip()
        for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


setup(
    name="safety-hat-mask-rcnn",
    version="1.0.0",
    description="Mask R-CNN safety-hat detection and instance segmentation",
    long_description=(ROOT / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    url="https://github.com/D-arouish/safety-hat-detection-mask-rcnn",
    author="Zakaria Darouich",
    license="MIT",
    packages=find_packages(include=("mrcnn", "mrcnn.*")),
    install_requires=read_requirements(),
    include_package_data=True,
    python_requires=">=3.7,<3.8",
)
