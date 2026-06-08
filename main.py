#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
English Vocabulary Learning Assistant
查询单词的意思、发音、词形变化、短语搭配和例句
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import json
import urllib.request
import urllib.error
import threading
import os
import sys
import tempfile
import subprocess
import time

# 尝试导入语音库（可选）
try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False


class VocabApp:
    def __init__(self, root):
        self.root = root
        self.root.title("English Vocabulary Assistant")
        self.root.geometry("900x700")

        # 加载配置
        self.config = self.load_config()

        # TTS 引擎初始化
        self.tts_engine = None
        if TTS_AVAILABLE:
            try:
                self.tts_engine = pyttsx3.init()
                self.tts_engine.setProperty('rate', 150)
            except:
                pass

        self.setup_ui()

    def load_config(self):
        """加载配置文件"""
        config_path = os.path.join(os.path.dirname(__file__), 'config.json')
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass

        # 默认配置
        default_config = {
            "api_key": "YOUR_DEEPSEEK_API_KEY_HERE",
            "api_base": "https://api.deepseek.com/v1",
            "model": "deepseek-v4-pro"
        }

        # 保存默认配置
        try:
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(default_config, f, indent=2, ensure_ascii=False)
        except:
            pass

        return default_config

    def setup_ui(self):
        """设置界面"""
        # 顶部框架
        top_frame = ttk.Frame(self.root, padding="10")
        top_frame.pack(fill=tk.X)

        # 输入区
        ttk.Label(top_frame, text="单词:", font=('Arial', 11)).pack(side=tk.LEFT, padx=5)

        self.word_entry = ttk.Entry(top_frame, font=('Arial', 12), width=30)
        self.word_entry.pack(side=tk.LEFT, padx=5)
        self.word_entry.bind('<Return>', lambda e: self.search_word())

        self.search_btn = ttk.Button(top_frame, text="查询", command=self.search_word)
        self.search_btn.pack(side=tk.LEFT, padx=5)

        # 发音按钮
        self.uk_pronounce_btn = ttk.Button(top_frame, text="🔊 英式", command=lambda: self.play_pronunciation('uk'), state=tk.DISABLED)
        self.uk_pronounce_btn.pack(side=tk.LEFT, padx=2)

        self.us_pronounce_btn = ttk.Button(top_frame, text="🔊 美式", command=lambda: self.play_pronunciation('us'), state=tk.DISABLED)
        self.us_pronounce_btn.pack(side=tk.LEFT, padx=2)

        # 设置按钮
        self.settings_btn = ttk.Button(top_frame, text="⚙️ 设置", command=self.show_settings)
        self.settings_btn.pack(side=tk.RIGHT, padx=5)

        # 分隔线
        ttk.Separator(self.root, orient='horizontal').pack(fill=tk.X, pady=5)

        # 结果显示区域
        result_frame = ttk.Frame(self.root, padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True)

        self.result_text = scrolledtext.ScrolledText(
            result_frame,
            font=('Microsoft YaHei UI', 10),
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.result_text.pack(fill=tk.BOTH, expand=True)

        # 配置文本标签样式
        self.result_text.tag_configure('title', font=('Arial', 16, 'bold'), foreground='#2c3e50')
        self.result_text.tag_configure('phonetic', font=('Arial', 12), foreground='#e74c3c')
        self.result_text.tag_configure('section', font=('Microsoft YaHei UI', 11, 'bold'), foreground='#3498db')
        self.result_text.tag_configure('pos', font=('Arial', 10, 'bold'), foreground='#27ae60')
        self.result_text.tag_configure('content', font=('Microsoft YaHei UI', 10), foreground='#34495e')
        self.result_text.tag_configure('example', font=('Arial', 9, 'italic'), foreground='#7f8c8d')

        # 状态栏
        self.status_var = tk.StringVar(value="准备就绪")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # 当前单词（用于发音）
        self.current_word = ""

    def show_settings(self):
        """显示设置对话框"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("设置")
        settings_window.geometry("500x300")
        settings_window.transient(self.root)
        settings_window.grab_set()

        # API Key
        ttk.Label(settings_window, text="DeepSeek API Key:", font=('Arial', 10)).pack(pady=(20, 5))
        api_key_entry = ttk.Entry(settings_window, width=60, show='*')
        api_key_entry.insert(0, self.config.get('api_key', ''))
        api_key_entry.pack(pady=5)

        # API Base
        ttk.Label(settings_window, text="API Base URL:", font=('Arial', 10)).pack(pady=(10, 5))
        api_base_entry = ttk.Entry(settings_window, width=60)
        api_base_entry.insert(0, self.config.get('api_base', 'https://api.deepseek.com/v1'))
        api_base_entry.pack(pady=5)

        # Model
        ttk.Label(settings_window, text="模型名称:", font=('Arial', 10)).pack(pady=(10, 5))
        model_entry = ttk.Entry(settings_window, width=60)
        model_entry.insert(0, self.config.get('model', 'deepseek-v4-pro'))
        model_entry.pack(pady=5)

        def save_settings():
            self.config['api_key'] = api_key_entry.get().strip()
            self.config['api_base'] = api_base_entry.get().strip()
            self.config['model'] = model_entry.get().strip()

            config_path = os.path.join(os.path.dirname(__file__), 'config.json')
            try:
                with open(config_path, 'w', encoding='utf-8') as f:
                    json.dump(self.config, f, indent=2, ensure_ascii=False)
                messagebox.showinfo("成功", "设置已保存")
                settings_window.destroy()
            except Exception as e:
                messagebox.showerror("错误", f"保存设置失败: {str(e)}")

        ttk.Button(settings_window, text="保存", command=save_settings).pack(pady=20)

    def search_word(self):
        """查询单词"""
        word = self.word_entry.get().strip()
        if not word:
            messagebox.showwarning("警告", "请输入单词")
            return

        if self.config.get('api_key', '').startswith('YOUR_'):
            messagebox.showerror("错误", "请先在设置中填入 DeepSeek API Key")
            self.show_settings()
            return

        self.current_word = word
        self.search_btn.config(state=tk.DISABLED)
        self.uk_pronounce_btn.config(state=tk.DISABLED)
        self.us_pronounce_btn.config(state=tk.DISABLED)

        # 清空结果区并显示加载动画
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"{word.upper()}\n\n", 'title')
        self.result_text.insert(tk.END, "正在连接 DeepSeek AI...\n", 'content')
        self.result_text.config(state=tk.DISABLED)

        self.status_var.set(f"正在查询: {word}...")

        # 在后台线程中查询
        thread = threading.Thread(target=self._search_word_thread, args=(word,))
        thread.daemon = True
        thread.start()

    def _search_word_thread(self, word):
        """后台查询线程（流式输出）"""
        try:
            self.query_deepseek_stream(word)
        except Exception as e:
            self.root.after(0, self.display_error, str(e))

    def query_deepseek_stream(self, word):
        """调用 DeepSeek API 查询单词（流式输出）"""
        prompt = f"""请详细分析英语单词 "{word}"，按以下格式返回：

1. 音标（英式和美式）
2. 词性和中文释义（如果有多个词性，分别列出）
3. 词形变化（名词复数、动词时态、形容词比较级、派生词等）
4. 常用短语搭配（特别是雅思和英语四六级考试常考的）
5. 例句（包括雅思/四六级真题例句，以及其他实用例句，每个例句要有中文翻译）

请用清晰的格式组织内容，便于阅读。"""

        api_url = f"{self.config['api_base']}/chat/completions"

        data = {
            "model": self.config['model'],
            "messages": [
                {"role": "system", "content": "你是一个专业的英语词汇教学助手，擅长分析单词的用法、搭配和在雅思、四六级考试中的应用。"},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "stream": True  # 启用流式输出
        }

        json_data = json.dumps(data).encode('utf-8')
        req = urllib.request.Request(
            api_url,
            data=json_data,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.config['api_key']}"
            },
            method='POST'
        )

        try:
            # 清空结果区，准备流式显示
            self.root.after(0, self._clear_result_for_stream)

            with urllib.request.urlopen(req, timeout=60) as response:
                buffer = ""
                for line in response:
                    line = line.decode('utf-8').strip()
                    if not line or line == "data: [DONE]":
                        continue

                    if line.startswith("data: "):
                        line = line[6:]  # 去掉 "data: " 前缀

                    try:
                        chunk = json.loads(line)
                        if 'choices' in chunk and len(chunk['choices']) > 0:
                            delta = chunk['choices'][0].get('delta', {})
                            content = delta.get('content', '')
                            if content:
                                buffer += content
                                # 每收到一段就更新显示
                                self.root.after(0, self._append_stream_content, content)
                    except json.JSONDecodeError:
                        continue

            # 流式完成后的处理
            self.root.after(0, self._stream_complete)

        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            raise Exception(f"API 错误 {e.code}: {error_body}")
        except urllib.error.URLError as e:
            raise Exception(f"网络错误: {str(e)}")

    def _clear_result_for_stream(self):
        """清空结果区，准备流式显示"""
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"{self.current_word.upper()}\n\n", 'title')
        self.result_text.config(state=tk.DISABLED)

    def _append_stream_content(self, content):
        """追加流式内容"""
        self.result_text.config(state=tk.NORMAL)
        self.result_text.insert(tk.END, content, 'content')
        self.result_text.see(tk.END)  # 自动滚动到底部
        self.result_text.config(state=tk.DISABLED)

    def _stream_complete(self):
        """流式输出完成"""
        # 启用发音按钮
        self.uk_pronounce_btn.config(state=tk.NORMAL)
        self.us_pronounce_btn.config(state=tk.NORMAL)
        self.search_btn.config(state=tk.NORMAL)
        self.status_var.set(f"查询完成: {self.current_word}")

    def query_deepseek(self, word):
        """调用 DeepSeek API 查询单词（非流式，备用）"""
        prompt = f"""请详细分析英语单词 "{word}"，按以下格式返回：

1. 音标（英式和美式）
2. 词性和中文释义（如果有多个词性，分别列出）
3. 词形变化（名词复数、动词时态、形容词比较级、派生词等）
4. 常用短语搭配（特别是雅思和英语四六级考试常考的）
5. 例句（包括雅思/四六级真题例句，以及其他实用例句，每个例句要有中文翻译）

请用清晰的格式组织内容，便于阅读。"""

        api_url = f"{self.config['api_base']}/chat/completions"

        data = {
            "model": self.config['model'],
            "messages": [
                {"role": "system", "content": "你是一个专业的英语词汇教学助手，擅长分析单词的用法、搭配和在雅思、四六级考试中的应用。"},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7
        }

        # 使用 urllib 代替 requests
        json_data = json.dumps(data).encode('utf-8')
        req = urllib.request.Request(
            api_url,
            data=json_data,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.config['api_key']}"
            },
            method='POST'
        )

        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                result = json.loads(response.read().decode('utf-8'))
                return result['choices'][0]['message']['content']
        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            raise Exception(f"API 错误 {e.code}: {error_body}")
        except urllib.error.URLError as e:
            raise Exception(f"网络错误: {str(e)}")

    def display_result(self, result):
        """显示查询结果"""
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)

        # 显示单词标题
        self.result_text.insert(tk.END, f"{self.current_word.upper()}\n", 'title')
        self.result_text.insert(tk.END, "\n")

        # 显示结果内容
        self.result_text.insert(tk.END, result, 'content')

        self.result_text.config(state=tk.DISABLED)

        # 启用发音按钮
        if self.tts_engine:
            self.pronounce_btn.config(state=tk.NORMAL)

        self.search_btn.config(state=tk.NORMAL)
        self.status_var.set(f"查询完成: {self.current_word}")

    def display_error(self, error_msg):
        """显示错误信息"""
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"查询失败\n\n", 'title')
        self.result_text.insert(tk.END, f"错误信息: {error_msg}\n\n", 'content')
        self.result_text.insert(tk.END, "请检查：\n", 'section')
        self.result_text.insert(tk.END, "1. API Key 是否正确\n", 'content')
        self.result_text.insert(tk.END, "2. 网络连接是否正常\n", 'content')
        self.result_text.insert(tk.END, "3. API 余额是否充足\n", 'content')
        self.result_text.config(state=tk.DISABLED)

        self.search_btn.config(state=tk.NORMAL)
        self.status_var.set("查询失败")

        messagebox.showerror("查询失败", error_msg)

    def play_pronunciation(self, accent='us'):
        """播放英式或美式发音"""
        if not self.current_word:
            return

        word = self.current_word.lower()

        # 使用有道词典的在线发音 API（免费）
        if accent == 'uk':
            # 英式发音
            audio_url = f"https://dict.youdao.com/dictvoice?audio={word}&type=1"
            self.status_var.set(f"正在播放英式发音: {word}")
        else:
            # 美式发音
            audio_url = f"https://dict.youdao.com/dictvoice?audio={word}&type=2"
            self.status_var.set(f"正在播放美式发音: {word}")

        # 在后台线程中下载并播放
        thread = threading.Thread(target=self._play_audio_thread, args=(audio_url, word))
        thread.daemon = True
        thread.start()

    def _play_audio_thread(self, audio_url, word):
        """后台线程下载并播放音频"""
        import tempfile
        import subprocess

        try:
            # 下载音频文件
            req = urllib.request.Request(audio_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                audio_data = response.read()

            # 保存到临时文件
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
            temp_file.write(audio_data)
            temp_file.close()

            # 使用 Windows 自带的播放器播放
            subprocess.run(['cmd', '/c', 'start', '/min', '', temp_file.name],
                          shell=False, creationflags=0x08000000)  # CREATE_NO_WINDOW

            # 等待播放完成后删除临时文件
            import time
            time.sleep(2)
            try:
                os.unlink(temp_file.name)
            except:
                pass

            self.root.after(0, lambda: self.status_var.set(f"查询完成: {word}"))

        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("发音失败", f"无法播放发音: {str(e)}\n请检查网络连接"))
            self.root.after(0, lambda: self.status_var.set(f"查询完成: {word}"))


def main():
    root = tk.Tk()
    app = VocabApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
