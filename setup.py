from setuptools import setup, find_packages

with open("README_transcript_app.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="transcript-quote-puller",
    version="1.0.0",
    author="Lisa",
    author_email="l.miklos-illes@lek.com",
    description="A Streamlit web application for extracting verbatim quotes from transcript documents",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/lisa-lek/transcript-quote-puller",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Text Processing :: Linguistic",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "transcript-quote-puller=transcript_quote_app:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
