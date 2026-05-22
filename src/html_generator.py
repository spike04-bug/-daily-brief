#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HTML生成模块

负责：
1. 设计页面布局和样式
2. 根据新闻数据生成HTML
3. 返回完整的HTML文档字符串
"""

from datetime import datetime
from typing import Dict, List, Any


def generate_html_head() -> str:
    """
    生成HTML的 <head> 部分

    包括：
    - 字符编码声明
    - 移动设备兼容性配置
    - CSS样式定义
    """
    return """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Daily Brief - 个人信息推送站">
    <title>Daily Brief - 每日信息简报</title>
    <style>
        /* ============= 全局样式 ============= */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            background-attachment: fixed;
            color: #333;
            line-height: 1.6;
        }

        /* ============= 容器 ============= */
        .container {
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
        }

        /* ============= 头部 ============= */
        header {
            background: white;
            border-radius: 10px;
            padding: 30px 20px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            text-align: center;
        }

        header h1 {
            font-size: 2.5em;
            color: #667eea;
            margin-bottom: 10px;
        }

        header p {
            color: #666;
            font-size: 0.95em;
        }

        .update-time {
            color: #999;
            font-size: 0.85em;
            margin-top: 10px;
        }

        /* ============= 话题分块 ============= */
        .topic-section {
            margin-bottom: 30px;
        }

        .topic-title {
            background: white;
            padding: 15px 20px;
            border-radius: 8px 8px 0 0;
            border-left: 5px solid #667eea;
            font-size: 1.3em;
            font-weight: bold;
            color: #333;
            margin-bottom: 0;
        }

        .topic-content {
            background: white;
            padding: 20px;
            border-radius: 0 0 8px 8px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }

        .no-news {
            color: #999;
            text-align: center;
            padding: 30px;
            font-style: italic;
        }

        /* ============= 新闻卡片 ============= */
        .news-card {
            border-left: 4px solid #667eea;
            padding: 15px;
            margin-bottom: 15px;
            background: #f9f9f9;
            border-radius: 4px;
            transition: all 0.3s ease;
        }

        .news-card:hover {
            background: #f0f0f0;
            transform: translateX(5px);
            box-shadow: 0 2px 8px rgba(102, 126, 234, 0.2);
        }

        .news-title {
            font-size: 1.1em;
            font-weight: bold;
            margin-bottom: 8px;
            color: #333;
        }

        .news-title a {
            color: #667eea;
            text-decoration: none;
        }

        .news-title a:hover {
            text-decoration: underline;
        }

        .news-summary {
            color: #666;
            font-size: 0.95em;
            margin-bottom: 10px;
            line-height: 1.5;
        }

        .news-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
            font-size: 0.85em;
            color: #999;
        }

        .meta-item {
            display: flex;
            align-items: center;
            gap: 5px;
        }

        .keywords {
            display: inline-flex;
            flex-wrap: wrap;
            gap: 5px;
        }

        .keyword-tag {
            background: #e8eaf6;
            color: #667eea;
            padding: 2px 8px;
            border-radius: 12px;
            font-size: 0.8em;
        }

        /* ============= 底部 ============= */
        footer {
            background: white;
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            color: #999;
            margin-top: 40px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            font-size: 0.9em;
        }

        footer a {
            color: #667eea;
            text-decoration: none;
        }

        /* ============= 响应式设计（手机） ============= */
        @media (max-width: 768px) {
            .container {
                padding: 10px;
            }

            header h1 {
                font-size: 1.8em;
            }

            .topic-title {
                font-size: 1.1em;
            }

            .news-card {
                padding: 12px;
            }

            .news-title {
                font-size: 1em;
            }

            .news-summary {
                font-size: 0.9em;
            }

            .news-meta {
                gap: 10px;
            }
        }
    </style>
</head>
"""


def generate_news_card(news_item) -> str:
    """
    生成单条新闻的HTML卡片

    参数：
        news_item: NewsItem对象

    返回：
        HTML字符串
    """
    # 提取关键词标签
    keywords_html = ""
    if news_item.matched_keywords:
        keywords_html = '<div class="keywords">'
        for keyword in news_item.matched_keywords:
            keywords_html += f'<span class="keyword-tag">{keyword}</span>'
        keywords_html += '</div>'

    # 构建HTML卡片
    card_html = f"""        <div class="news-card">
            <div class="news-title">
                <a href="{news_item.url}" target="_blank">{news_item.title}</a>
            </div>
            <div class="news-summary">
                {news_item.summary}
            </div>
            <div class="news-meta">
                <span class="meta-item">📌 来源: {news_item.source}</span>
                <span class="meta-item">📅 {news_item.published}</span>
            </div>
            {keywords_html}
        </div>
"""
    return card_html


def generate_topic_section(topic_id: str, topic_data: dict) -> str:
    """
    生成一个话题分块（包含标题和所有新闻卡片）

    参数：
        topic_id: 话题ID（用作HTML id）
        topic_data: 话题数据字典，包含：
                    - name: 话题名称
                    - news: NewsItem列表
                    - keywords: 关键词列表
                    - focus: 关注点列表

    返回：
        HTML字符串
    """
    topic_name = topic_data['name']
    news_list = topic_data.get('news', [])

    # 开始构建话题分块
    html = f"""    <section class="topic-section" id="topic-{topic_id}">
        <h2 class="topic-title">{topic_name}</h2>
        <div class="topic-content">
"""

    # 检查是否有新闻
    if not news_list:
        html += """            <div class="no-news">
                📭 暂无相关新闻更新
            </div>
"""
    else:
        # 生成每条新闻的卡片
        for news_item in news_list:
            html += generate_news_card(news_item)

    html += """        </div>
    </section>
"""
    return html


def generate_html_body(topics_with_news: Dict[str, dict]) -> str:
    """
    生成HTML的 <body> 部分

    参数：
        topics_with_news: 字典，格式为
                         {
                            'topic_id': {
                                'name': '话题名',
                                'news': [NewsItem, ...],
                                'keywords': [...],
                                'focus': [...]
                            },
                            ...
                         }

    返回：
        HTML字符串
    """
    # 生成当前更新时间
    now = datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')

    body_html = f"""<body>
    <div class="container">
        <!-- 头部 -->
        <header>
            <h1>📰 Daily Brief</h1>
            <p>个人信息推送站</p>
            <div class="update-time">最后更新: {now}</div>
        </header>

        <!-- 主体：各话题分块 -->
        <main>
"""

    # 为每个话题生成分块
    for topic_id, topic_data in topics_with_news.items():
        body_html += generate_topic_section(topic_id, topic_data)

    # 底部
    body_html += """        </main>

        <!-- 底部 -->
        <footer>
            <p>
                🤖 由 <a href="https://github.com/spike04-bug/daily-brief" target="_blank">Daily Brief</a> 自动生成
            </p>
            <p style="margin-top: 10px; font-size: 0.85em;">
                下一次更新: 明天 08:00 (Asia/Shanghai)
            </p>
        </footer>
    </div>
</body>
</html>"""

    return body_html


def generate_complete_html(topics_with_news: Dict[str, dict]) -> str:
    """
    生成完整的HTML文档

    这个函数是主入口，组合head和body

    参数：
        topics_with_news: 所有话题及其新闻的数据

    返回：
        完整的HTML字符串（可直接保存为.html文件）
    """
    head = generate_html_head()
    body = generate_html_body(topics_with_news)
    return head + body


if __name__ == '__main__':
    # 测试代码：用假数据生成HTML
    print("🧪 测试HTML生成...\n")

    from news_fetcher import NewsItem

    # 创建测试数据
    test_news = NewsItem(
        title="RWA市场规模突破100亿美元",
        url="https://example.com/news/1",
        source="CoinDesk",
        published="2026-05-22 10:30",
        summary="BlackRock和Ondo Finance等机构推动RWA市场快速增长，国债代币化和房产token化成为新热点...",
        matched_keywords=["RWA tokenization", "国债代币化"]
    )

    test_topics = {
        'rwa': {
            'name': 'RWA现实资产代币化',
            'news': [test_news],
            'keywords': ['RWA', '代币化'],
            'focus': ['市场规模', '监管政策']
        },
        'ai': {
            'name': 'AI行业动态',
            'news': [],
            'keywords': ['AI Agent', 'Claude'],
            'focus': ['工具生态']
        }
    }

    html_content = generate_complete_html(test_topics)
    print("✅ HTML生成成功！")
    print(f"📄 生成的HTML长度: {len(html_content)} 字符\n")

    # 保存测试文件
    test_output = "test_output.html"
    with open(test_output, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"💾 测试文件已保存到: {test_output}")
