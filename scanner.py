import os

SKIP_DIRS = {"venv", ".venv", "__pycache__", ".git", ".pytest_cache", ".mypy_cache", "build", "dist"}


def find_python_files(directory):
    """遍历指定目录，返回所有 .py 文件的路径列表，自动跳过虚拟环境与缓存目录。"""
    py_files = []
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for file in files:
            if file.endswith(".py"):
                py_files.append(os.path.join(root, file))
    return py_files