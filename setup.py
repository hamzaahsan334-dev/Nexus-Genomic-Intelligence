from setuptools import setup, find_packages

setup(
    name="nexusgen_ai",
    version="1.0.0",
    description="Enterprise-Grade Multi-Agent Framework for Scientific Discovery",
    author="NexusGen Team",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[
        "numpy",
        "pandas",
        "tqdm",
        "openai",
        "anthropic",
        "google-generativeai",
        "python-dotenv",
    ],
)
