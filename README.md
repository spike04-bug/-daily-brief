# Daily Brief - 个人信息推送站

自动抓取RWA、AI、股票等话题的最新动态，每天生成一份简洁的信息简报。

## 📋 功能

- 📰 多话题新闻聚合（RWA、AI行业、A股美股）
- 🤖 自动抓取关键新闻（基于关键词）
- 🎨 生成简洁的卡片式网页
- 📱 手机友好的响应式设计
- ⚙️ GitHub Actions定时运行（每天8点）
- 🌐 GitHub Pages免费托管

## 🏗️ 项目结构

```
daily-brief/
├── src/
│   ├── main.py              # 主脚本：协调整个流程
│   ├── topics.json          # 话题和关键词配置
│   └── template.html        # HTML页面模板（后续添加）
├── docs/
│   └── index.html           # 生成的网页（GitHub Pages部署）
├── .github/
│   └── workflows/
│       └── update.yml       # GitHub Actions定时任务配置
└── README.md                # 项目说明
```

## 🚀 使用方法

### 本地测试运行

```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖（暂无，后续添加）
# pip install -r requirements.txt

# 运行脚本
python src/main.py
```

### 配置话题和关键词

编辑 `src/topics.json`，添加你想关注的话题和关键词。

## 📝 开发进度

- [x] Step 1: 项目初始化（目录结构、配置文件）
- [ ] Step 2: 数据模型和配置管理
- [ ] Step 3: 新闻抓取函数
- [ ] Step 4: HTML生成器
- [ ] Step 5: 本地测试
- [ ] Step 6: GitHub部署
- [ ] Step 7: GitHub Actions配置
- [ ] Step 8: 验证定时运行

## 📚 学习目标

通过这个项目学习：
- Python基础（函数、模块、文件I/O、JSON处理）
- API调用和数据爬取
- HTML字符串生成
- Git版本控制
- GitHub Actions自动化

## 📄 许可证

MIT
