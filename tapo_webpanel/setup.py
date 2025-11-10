from setuptools import setup, find_packages

setup(
    name="tapo-webpanel",
    version="0.1.0",
    author="Yavor Vidolov",
    author_email="yavorvvv@gmail.com",
    description="A web panel for managing Tapo plug devices",
    url="https://github.com/yvvidolov/tapo_webpanel",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        "fastapi>=0.104.0",
        "uvicorn[standard]>=0.24.0",
        "jinja2>=3.1.0",
        "python-multipart>=0.0.6",
        "tapo>=0.8.7",
        "requests>=2.31.0",
    ],
    entry_points={
        "console_scripts": [
            "tapo-webpanel=tapo_webpanel.main:main",
        ],
    },
)
