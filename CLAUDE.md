# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

English Vocabulary Assistant - 一个基于 DeepSeek AI 的英语单词学习桌面应用程序。

用户输入单词后，程序调用 DeepSeek API 返回：
- 词性标注的中文释义
- 音标（英式/美式）
- 词形变化
- 雅思/四六级常考短语搭配
- 雅思/四六级例句及其他实用例句

## Architecture

### 技术栈
- **GUI**: Python Tkinter（跨平台原生界面）
- **HTTP 客户端**: urllib（Python 标准库，无需额外依赖）
- **语音引擎**: pyttsx3（可选，用于单词发音）
- **AI 模型**: DeepSeek V4 Pro

### 核心文件

- `main.py` - 主程序，包含 GUI 和 API 调用逻辑
- `config.json` - 配置文件，存储 API Key、API Base URL、模型名称
- `启动程序.bat` - Windows 批处理脚本，双击启动
- `使用说明.txt` - 用户使用指南

### 程序流程

1. 用户输入单词 → 点击查询按钮
2. 前台禁用按钮 → 后台线程发起 API 请求
3. 构造 prompt（包含格式要求）→ 调用 DeepSeek Chat API
4. 解析 JSON 响应 → 提取 AI 生成的内容
5. 在 ScrolledText 组件中显示结果
6. 启用发音按钮（如果 pyttsx3 可用）

## Development Commands

### 运行程序

```bash
python main.py
```

### 测试 API 连接（可选）

```python
import urllib.request
import json

api_key = "YOUR_API_KEY"
req = urllib.request.Request(
    "https://api.deepseek.com/v1/chat/completions",
    data=json.dumps({
        "model": "deepseek-v4-pro",
        "messages": [{"role": "user", "content": "Hello"}]
    }).encode('utf-8'),
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
)
with urllib.request.urlopen(req, timeout=10) as resp:
    print(json.loads(resp.read()))
```

### 打包成 EXE（可选）

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "EnglishVocab" main.py
```

打包后需要将 `config.json` 放在 exe 同目录。

## Key Design Decisions

### 为什么用 urllib 而不是 requests？

用户环境存在网络代理配置问题，导致 pip 无法安装 requests 库。urllib 是 Python 标准库，无需安装，兼容性最强。

### API 调用策略

- **后台线程**：避免 GUI 阻塞（Tkinter 是单线程）
- **超时设置**：60 秒（DeepSeek API 响应较慢时）
- **错误处理**：捕获 HTTPError 和 URLError，向用户展示友好错误信息

### Prompt 设计

Prompt 明确要求 AI 返回：
1. 音标
2. 词性 + 释义
3. 词形变化
4. 短语搭配（强调雅思/四六级）
5. 例句（强调雅思/四六级真题）

这样可以确保返回内容的结构化和针对性。

### 配置管理

- 首次运行自动生成 `config.json` 模板
- 用户可通过 GUI 设置对话框修改配置
- API Key 在设置界面中以 `show='*'` 显示（隐私保护）

## Environment Notes

- 用户系统：Windows 11（中文环境）
- Python 环境：已安装 Anaconda（但 conda/pip 网络均有问题）
- 字体：使用 Microsoft YaHei UI 显示中文（Windows 预装字体）

## Known Limitations

1. **必须联网**：无离线词库，完全依赖 DeepSeek API
2. **查询成本**：每次查询消耗 ~800 tokens（约 ¥0.002-0.003）
3. **发音库可选**：pyttsx3 在某些环境安装困难，程序已做兼容处理（缺失时不影响主功能）
4. **API 响应时间**：通常 2-5 秒，慢时可能 10+ 秒

## Future Enhancements

- 添加查询历史记录
- 支持批量导入单词本
- 缓存已查询单词（减少 API 调用）
- 导出查询结果为 PDF/Word
- 增加生词本和复习功能
