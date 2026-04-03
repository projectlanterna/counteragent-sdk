from setuptools import setup, find_packages

setup(
    name="counteragent",
    version="0.1.0",
    description="AI agent detection and fingerprinting SDK",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="CounterAgent",
    author_email="api@counteragent.io",
    url="https://counteragent.io",
    project_urls={
        "Documentation": "https://docs.counteragent.io",
        "API Reference": "https://api.counteragent.io/v1",
        "Source": "https://github.com/perthpieshop/counteragent-sdk",
    },
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=["httpx>=0.24.0"],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3",
        "Topic :: Security",
        "Topic :: Internet :: WWW/HTTP",
    ],
)
