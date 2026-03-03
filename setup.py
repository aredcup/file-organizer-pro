from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="file-organizer-pro",
    version="1.0.0",
    author="EvoClaw",
    author_email="support@example.com",
    description="一键文件整理大师 - 自动分类、重命名、整理文件",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/evoclaw/file-organizer-pro",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Utilities :: File Management",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "file-organizer=file_organizer:main",
        ],
    },
    keywords="file organizer productivity automation",
    project_urls={
        "Bug Reports": "https://github.com/evoclaw/file-organizer-pro/issues",
        "Source": "https://github.com/evoclaw/file-organizer-pro",
    },
)
