#!/usr/bin/env python3
"""
Inspiration Generator - Generate random creative prompts for writing, art, coding, and more!
"""

import random
import json
from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class Prompt:
    """A creative prompt with multiple elements."""
    theme: str
    medium: str
    constraint: str
    twist: str
    emotion: str

    def __str__(self) -> str:
        return (
            f"🎨 主题: {self.theme}\n"
            f"🖼️ 媒介: {self.medium}\n"
            f"⚡ 限制: {self.constraint}\n"
            f"🔄 转折: {self.twist}\n"
            f"💭 情感: {self.emotion}"
        )


class InspirationGenerator:
    """Generate creative inspiration prompts."""

    def __init__(self, data_file: str = "data.json"):
        self.data = self._load_data(data_file)

    def _load_data(self, data_file: str) -> Dict[str, List[str]]:
        """Load prompt elements from JSON data file."""
        default_data = {
            "themes": [
                "时间旅行", "孤独", "重生", "秘密", "成长",
                "友谊", "背叛", "探索", "救赎", "创造",
                "失去", "发现", "冒险", "谜题", "勇气",
                "爱情", "仇恨", "希望", "绝望", "记忆"
            ],
            "mediums": [
                "短篇小说", "水彩画", "Python 脚本", "诗歌",
                "数字艺术", "角色扮演游戏", "漫画", "短视频",
                "雕塑", "音乐", "博客文章", "网页应用",
                "摄影集", "播客", "舞台剧", "电子游戏"
            ],
            "constraints": [
                "必须包含雨", "没有对话", "使用三种颜色",
                "时间限制在一天内", "以倒叙方式讲述",
                "只能使用名词", "背景设定在太空",
                "必须有一个循环", "主角是动物",
                "不使用数字", "场景发生在图书馆",
                "所有角色都是虚构的", "必须包含一封信",
                "发生在未来 100 年", "只有一个场景"
            ],
            "twists": [
                "主角是反派", "一切都是梦", "时间倒流",
                "看似善良的角色其实是间谍", "宝藏是诅咒",
                "拯救世界的代价是牺牲所爱",
                "敌人其实是未来的自己", "魔法其实是科学",
                "普通物品是关键", "盟友在最后一刻背叛",
                "开头就是结局", "看似无害的举动引发灾难",
                "主角已经死了", "预言是假的"
            ],
            "emotions": [
                "怀旧", "焦虑", "喜悦", "恐惧", "平静",
                "愤怒", "悲伤", "希望", "惊讶", "厌恶",
                "信任", "嫉妒", "骄傲", "羞愧", "爱",
                "孤独", "兴奋", "无聊", "好奇", "困惑"
            ]
        }

        try:
            with open(data_file, "r", encoding="utf-8") as f:
                return {**default_data, **json.load(f)}
        except FileNotFoundError:
            return default_data

    def generate(self) -> Prompt:
        """Generate a random creative prompt."""
        return Prompt(
            theme=random.choice(self.data["themes"]),
            medium=random.choice(self.data["mediums"]),
            constraint=random.choice(self.data["constraints"]),
            twist=random.choice(self.data["twists"]),
            emotion=random.choice(self.data["emotions"])
        )

    def generate_multiple(self, count: int) -> List[Prompt]:
        """Generate multiple random prompts."""
        return [self.generate() for _ in range(count)]


def main():
    """Main CLI entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Inspiration Generator - Generate random creative prompts"
    )
    parser.add_argument(
        "-n", "--count", type=int, default=1,
        help="Number of prompts to generate (default: 1)"
    )
    parser.add_argument(
        "-d", "--data", type=str, default="data.json",
        help="Path to custom data JSON file (default: data.json)"
    )
    parser.add_argument(
        "--web", action="store_true",
        help="Start web interface instead of CLI"
    )

    args = parser.parse_args()

    if args.web:
        start_web_app(args.data)
    else:
        generator = InspirationGenerator(args.data)
        prompts = generator.generate_multiple(args.count)

        print("✨ 灵感生成器 ✨\n")
        for i, prompt in enumerate(prompts, 1):
            print(f"--- 灵感 #{i} ---")
            print(prompt)
            print()


def start_web_app(data_file: str):
    """Start a simple Flask web interface."""
    try:
        from flask import Flask, render_template_string, jsonify

        app = Flask(__name__)
        generator = InspirationGenerator(data_file)

        HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>✨ 灵感生成器</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            padding: 40px;
            max-width: 600px;
            width: 100%;
        }
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 2rem;
        }
        .prompt {
            background: #f8f9fa;
            border-radius: 12px;
            padding: 25px;
            margin-bottom: 25px;
            line-height: 1.8;
        }
        .prompt-item {
            margin: 10px 0;
            display: flex;
            gap: 10px;
        }
        .prompt-label {
            font-weight: bold;
            color: #667eea;
            min-width: 60px;
        }
        .prompt-value {
            color: #333;
        }
        button {
            width: 100%;
            padding: 15px;
            font-size: 1.1rem;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
        }
        button:active {
            transform: translateY(0);
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>✨ 灵感生成器</h1>
        <div class="prompt" id="prompt">
            <div class="prompt-item">
                <span class="prompt-label">🎨 主题:</span>
                <span class="prompt-value" id="theme">点击下方按钮获取灵感</span>
            </div>
        </div>
        <button onclick="generateInspiration()">🔄 生成新灵感</button>
    </div>

    <script>
        async function generateInspiration() {
            const response = await fetch('/api/generate');
            const data = await response.json();
            document.getElementById('theme').textContent = data.theme;
            document.getElementById('prompt').innerHTML = `
                <div class="prompt-item">
                    <span class="prompt-label">🎨 主题:</span>
                    <span class="prompt-value">${data.theme}</span>
                </div>
                <div class="prompt-item">
                    <span class="prompt-label">🖼️ 媒介:</span>
                    <span class="prompt-value">${data.medium}</span>
                </div>
                <div class="prompt-item">
                    <span class="prompt-label">⚡ 限制:</span>
                    <span class="prompt-value">${data.constraint}</span>
                </div>
                <div class="prompt-item">
                    <span class="prompt-label">🔄 转折:</span>
                    <span class="prompt-value">${data.twist}</span>
                </div>
                <div class="prompt-item">
                    <span class="prompt-label">💭 情感:</span>
                    <span class="prompt-value">${data.emotion}</span>
                </div>
            `;
        }
    </script>
</body>
</html>
        """

        @app.route("/")
        def index():
            return render_template_string(HTML_TEMPLATE)

        @app.route("/api/generate")
        def api_generate():
            prompt = generator.generate()
            return jsonify({
                "theme": prompt.theme,
                "medium": prompt.medium,
                "constraint": prompt.constraint,
                "twist": prompt.twist,
                "emotion": prompt.emotion
            })

        print("🌐 Web interface starting at http://localhost:5000")
        app.run(debug=True, host="0.0.0.0", port=5000)

    except ImportError:
        print("❌ Flask is required for the web interface.")
        print("Install it with: pip install flask")
        exit(1)


if __name__ == "__main__":
    main()
