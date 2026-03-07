# ✨ 灵感生成器 (Inspiration Generator)

一个简单而强大的创意灵感生成器，为写作、艺术、编程等创作活动提供随机的灵感提示！

## 🚀 功能特性

- 🎲 随机生成包含主题、媒介、限制、转折和情感的完整灵感提示
- 🖥️ 支持命令行界面 (CLI)
- 🌐 支持漂亮的 Web 界面
- 📝 可自定义灵感元素（通过 JSON 文件）
- 🎨 精美的渐变色设计

## 📦 安装

### 1. 克隆或下载项目

```bash
git clone https://github.com/RiddleTangent/inspiration-generator.git
cd inspiration-generator
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

或者单独安装 Flask（如果你只需要 Web 界面）：

```bash
pip install flask
```

## 🎮 使用方法

### 命令行界面 (CLI)

#### 生成单个灵感

```bash
python app.py
```

#### 生成多个灵感

```bash
python app.py -n 5
```

#### 使用自定义数据文件

```bash
python app.py -d my-custom-data.json
```

### Web 界面

启动 Web 服务器：

```bash
python app.py --web
```

然后在浏览器中打开：http://localhost:5000

## 📝 自定义灵感元素

你可以通过创建一个 `data.json` 文件来自定义灵感元素：

```json
{
  "themes": ["你的主题1", "你的主题2"],
  "mediums": ["你的媒介1", "你的媒介2"],
  "constraints": ["你的限制1", "你的限制2"],
  "twists": ["你的转折1", "你的转折2"],
  "emotions": ["你的情感1", "你的情感2"]
}
```

你的自定义数据会与默认数据合并，所以你只需要指定你想修改的部分！

## 📄 示例输出

### CLI 输出

```
✨ 灵感生成器 ✨

--- 灵感 #1 ---
🎨 主题: 时间旅行
🖼️ 媒介: 短篇小说
⚡ 限制: 必须包含雨
🔄 转折: 主角是反派
💭 情感: 怀旧

```

### Web 界面

打开 http://localhost:5000 后，你会看到一个漂亮的界面，点击按钮即可生成新灵感！

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

Apache-2.0 © 2026 老谭

## 🔗 链接

- GitHub: https://github.com/RiddleTangent/inspiration-generator
- GitCode: https://gitcode.com/RiddleTan/inspiration-generator
