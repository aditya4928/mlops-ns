from setuptools import find_packages,setup
from typing import List

def get_requirements() -> list[str]:
    requirements = []
    try:
        with open("requirements.txt", "r") as file:
            for line in file:
                req = line.strip()

                # skip empty line or "-e ."
                if req and req != "-e .":
                    requirements.append(req)

        return requirements

    except FileNotFoundError:
        print("requirements.txt file not found")
        return []


setup(
    name="ml-network-security",
    version="0.0.1",
    author="Aditya Pratap Singh",
    author_email="pratapaditya521@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)