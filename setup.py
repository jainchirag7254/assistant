"""
ARIA Setup Configuration
Personal Cognitive AI Operating System
"""
from setuptools import setup, find_packages
import os

# Read README
def read_file(filename):
    """Read file content."""
    filepath = os.path.join(os.path.dirname(__file__), filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    return ''

setup(
    name='aria-os',
    version='0.1.0',
    description='ARIA - Adaptive Reasoning Intelligence Assistant',
    long_description=read_file('README.md'),
    long_description_content_type='text/markdown',
    author='ARIA Contributors',
    author_email='',
    url='https://github.com/aria-os/aria',
    license='MIT',
    packages=find_packages(),
    include_package_data=True,
    install_requires=read_file('requirements.txt').splitlines(),
    entry_points={
        'console_scripts': [
            'aria=aria:main',
        ],
    },
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.11',
    keywords='ai assistant memory psychology agents langgraph',
    project_urls={
        'Documentation': 'https://github.com/aria-os/aria/wiki',
        'Source': 'https://github.com/aria-os/aria',
        'Tracker': 'https://github.com/aria-os/aria/issues',
    },
)
