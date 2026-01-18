"""
Setup script for UAE Smart Government AI Assistant
Professional packaging for portfolio presentation
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the contents of README.md
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

setup(
    name="uae-smart-gov-ai",
    version="1.0.0",
    author="Mohammad Hani Reza",
    author_email="mhani2850@gmail.com",
    description="Enterprise AI Assistant for UAE Government Services",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Hani-Reza/uae-smart-gov-ai",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "Intended Audience :: Government",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Office/Business :: Office Suites",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
    ],
    python_requires=">=3.8",
    install_requires=[
        "streamlit>=1.28.0",
        "langchain>=0.1.0",
        "langchain-community>=0.0.10",
        "faiss-cpu>=1.7.4",
        "sentence-transformers>=2.2.2",
        "huggingface-hub>=0.20.0",
        "pypdf>=3.17.0",
        "python-docx>=1.1.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.5.0",
        "numpy>=1.24.0",
        "pandas>=2.1.0",
    ],
    extras_require={
        "dev": [
            "black>=23.0.0",
            "flake8>=6.0.0",
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
        ],
        "arabic": [
            "camel-tools>=1.3.0",  # Arabic NLP tools
        ],
    },
    package_data={
        "": ["data/government_docs/*.txt", "data/government_docs/*.pdf"],
    },
    entry_points={
        "console_scripts": [
            "uae-gov-ai=app:main",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/Hani-Reza/uae-smart-gov-ai/issues",
        "Source": "https://github.com/Hani-Reza/uae-smart-gov-ai",
        "Documentation": "https://github.com/Hani-Reza/uae-smart-gov-ai/wiki",
    },
)