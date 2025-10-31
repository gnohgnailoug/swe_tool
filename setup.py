from setuptools import setup, find_packages

setup(
    name="tool-set",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "chardet",
    ],
    entry_points={
        "console_scripts": [
            "execute_bash = tool_set.execute_bash:main",
            "file_editor = tool_set.file_editor:main",
            "finish = tool_set.finish:main",
            "search = tool_set.search:main",
            "search_dir = tool_set.search_dir:main",
            "str_replace_editor = tool_set.str_replace_editor:main",
            "submit = tool_set.submit:main",
        ],
    },
)
