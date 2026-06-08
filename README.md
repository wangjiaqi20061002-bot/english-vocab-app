# English Vocabulary Assistant

一个基于 DeepSeek AI 的英语单词学习桌面工具，帮助你快速查询单词的详细信息。

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.7+-green.svg)

## ✨ 功能特性

- ✅ **词义查询**：显示单词的各词性中文释义（动词、名词、形容词等）
- ✅ **音标显示**：英式和美式音标
- ✅ **真人发音**：英式/美式真人发音（在线免费）
- ✅ **流式输出**：AI 边生成边显示，无需等待
- ✅ **词形变化**：名词复数、动词时态、形容词比较级、派生词等
- ✅ **短语搭配**：雅思和四六级常考短语
- ✅ **例句展示**：雅思/四六级真题例句 + 实用例句（含中文翻译）

## 📸 截图

![主界面](https://via.placeholder.com/800x600.png?text=English+Vocabulary+Assistant)

## 🚀 快速开始

### 前置要求

- Python 3.7 或更高版本
- DeepSeek API Key（从 [DeepSeek 开放平台](https://platform.deepseek.com/) 获取）

### 安装步骤

1. **克隆项目**

```bash
git clone https://github.com/YOUR_USERNAME/english-vocab-app.git
cd english-vocab-app
```

2. **配置 API Key**

复制配置模板并填入你的 API Key：

```bash
cp config.example.json config.json
```

编辑 `config.json`，将 `YOUR_DEEPSEEK_API_KEY_HERE` 替换为你的实际 API Key。

3. **运行程序**

**Windows:**
```bash
# 双击运行
启动程序.bat

# 或命令行运行
python main.py
```

**Mac/Linux:**
```bash
python3 main.py
```

## 💡 使用方法

1. 启动程序后，在输入框中输入英语单词（例如：`abandon`）
2. 点击 **查询** 按钮，或直接按 **Enter** 键
3. 等待 AI 返回结果（流式显示，通常 0.5 秒后开始出现内容）
4. 点击 **🔊 英式** 或 **🔊 美式** 按钮可播放真人发音

## 🔧 配置说明

### config.json 结构

```json
{
  "api_key": "YOUR_DEEPSEEK_API_KEY_HERE",
  "api_base": "https://api.deepseek.com/v1",
  "model": "deepseek-v4-pro"
}
```

也可以在程序中点击 **⚙️ 设置** 按钮进行配置。

## 💰 费用说明

- 使用 DeepSeek V4 Pro 模型
- 每次查询约消耗 600-1000 tokens
- 单次查询成本约 ¥0.002-0.003（不到 1 分钱）
- 发音功能使用免费的有道词典 API，无额外费用

## 🛠️ 技术栈

- **GUI**: Python Tkinter（跨平台原生界面）
- **HTTP 客户端**: urllib（Python 标准库）
- **AI 模型**: DeepSeek V4 Pro
- **发音 API**: 有道词典（免费）

## 📦 打包成 EXE（可选）

如需打包成独立的 .exe 文件：

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "EnglishVocab" main.py
```

打包后的 .exe 文件在 `dist` 文件夹中，运行时需要将 `config.json` 放在同一目录下。

## 🐛 常见问题

### 查询失败？

1. 检查 `config.json` 中的 API Key 是否正确
2. 确认网络连接正常
3. 检查 DeepSeek 账户余额是否充足

### 发音无法播放？

1. 确认网络连接正常
2. 检查系统音量是否打开
3. 确认单词拼写正确

## 🗺️ 开发路线图

- [ ] 添加查询历史记录
- [ ] 支持批量导入单词本
- [ ] 缓存已查询单词（减少 API 调用）
- [ ] 导出查询结果为 PDF/Word
- [ ] 增加生词本和复习功能
- [ ] 支持离线词库

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的改动 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 👤 作者

Created with ❤️ by [Your Name]

## 🙏 致谢

- [DeepSeek](https://www.deepseek.com/) - 提供强大的 AI 模型
- [有道词典](https://dict.youdao.com/) - 提供免费发音 API

