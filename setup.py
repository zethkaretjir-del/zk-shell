from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="zk-shell",
    version="0.1.0",
    author="RianModss (Zeth Karetji)",
    author_email="zethkaretjir@gmail.com",  # GANTI DENGAN EMAILMU
    description="The Ultimate Termux Scripting Framework - Make your Termux scripts beautiful and powerful.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/zethkaretjir-del/zk-shell",  # GANTI DENGAN URL REPO-MU
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: Android",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Terminals",
        "Topic :: Utilities",
    ],
    python_requires=">=3.6",
    install_requires=[
        "requests",
    ],
    extras_require={
        "dev": [
            "pytest",
            "black",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/zethkaretjir-del/zk-shell/issues",
        "Source": "https://github.com/zethkaretjir-del/zk-shell",
    },
)m
