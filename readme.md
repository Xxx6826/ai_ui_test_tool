# AI 驱动的 Web UI 自动化测试工具

## 📖 项目简介
本项目使用 **Python + Selenium + Pytest + DeepSeek AI** 实现了一个智能化的 Web UI 自动化测试框架。通过调用 DeepSeek 大模型自动生成页面操作步骤，并使用 Selenium 在真实浏览器中执行这些操作，实现了“自然语言驱动”的 UI 自动化测试。

## 🚀 核心功能
- **AI 自动生成操作步骤**：只需用自然语言描述页面，AI 即可自动生成点击、输入、检查等操作步骤
- **真实浏览器操作**：基于 Selenium WebDriver，在 Chrome 浏览器中执行真实的点击和输入
- **数据驱动测试**：使用 Pytest 的 `parametrize` 装饰器，自动遍历 AI 生成的每一步操作
- **页面元素映射**：支持将 AI 生成的文字描述（如“用户名输入框”）映射到真实的 HTML 元素 ID

## 🛠️ 技术栈
- Python 3.11
- Selenium（Web 自动化）
- Pytest（测试框架）
- DeepSeek API（AI 生成步骤）
- WebDriver Manager（自动管理浏览器驱动）

## 📁 项目结构
```

ai_ui_test_tool/
├── config.py          # 配置文件（API Key 从环境变量读取）
├── ai_client.py       # AI 调用逻辑（与 DeepSeek 交互）
├── ui_runner.py       # 测试执行文件（Pytest + Selenium）
├── test_page.html     # 本地测试页面（被测对象）
└── README.md          # 项目说明文档

```

## 🔧 快速开始

### 1. 安装依赖
```bash
pip install selenium pytest webdriver-manager requests
```

2. 设置环境变量

在系统环境变量中添加：

· 变量名：DEEPSEEK_API_KEY
· 变量值：你的 DeepSeek API Key（sk-...）

3. 运行测试

```bash
pytest ui_runner.py -v -s
```

· -v：显示详细结果
· -s：显示 print 输出，方便调试

🎯 测试场景说明

本项目的被测页面是 test_page.html，一个模拟登录页面，包含：

· 用户名输入框（id="username"）
· 密码输入框（id="password"）
· 登录按钮（id="loginBtn"）

AI 会根据 PAGE_DESCRIPTION 自动生成操作步骤，Selenium 会执行这些步骤并验证结果。

📊 运行效果

运行测试后，会看到 Chrome 浏览器自动打开，依次执行：

1. 输入用户名
2. 输入密码
3. 点击登录按钮
4. 检查页面标题

📅 更新日志

· 2026.07.18：项目初始化，支持 AI 驱动的 UI 自动化测试

👨‍💻 作者

· GitHub: Xxx6826

```