# CodeStat · Python 代码统计工具

一个命令行工具：扫描指定目录下的 Python 文件，统计有效代码行数，输出明细报告。

## 功能

- 递归遍历目录，自动跳过 `venv/`、`__pycache__/`、`.git/`
- 逐文件统计**有效代码行**（忽略空行）
- 输出报告：每个文件的行数 + 总计

## 快速开始

```bash
pip install -r requirements.txt

python codestat_main.py              # 统计当前目录
python codestat_main.py D:\projects  # 统计指定目录
```

## 输出示例

```text
========================================
代码统计报告 (CodeStat)
========================================
 📄 ./codestat_main.py: 17 行
 📄 ./analyzer.py: 24 行
 📄 ./scanner.py: 14 行
----------------------------------------
一共扫描了 6 个文件, 总共有 312 行有效代码
========================================
```

## 项目结构

```text
codestat/
├── codestat_main.py   # 命令行入口
├── scanner.py         # 目录遍历，收集 .py 文件
├── analyzer.py        # CodeAnalyzer：累计文件数、行数与明细
├── reporter.py        # 报表格式化输出
├── utils.py           # 单文件行数统计
└── tests/             # pytest 单元测试
```

## 运行测试

```bash
pytest
```

## 待改进

- **`scanner.find_python_files()` 有缩进错误**：`return py_files` 写在了 `for` 循环内部，导致只扫描顶层目录就返回，子目录不会被统计。修复方式是把它移到循环外、函数末尾。
- `utils.count_lines()` 与 `CodeAnalyzer.analyze_file()` 统计逻辑重复，可考虑合并。
- 目前只统计"总行数"，尚未区分代码行、注释行与空行。

## 依赖

运行只需 Python 标准库；测试依赖 `pytest`。
