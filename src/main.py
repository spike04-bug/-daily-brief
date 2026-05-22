#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Daily Brief - 个人信息推送站
抓取RWA、AI、股票等话题的最新动态，生成静态网页

执行流程：
1. 读取topics.json配置
2. 根据关键词抓取新闻（暂时用mock数据）
3. 生成HTML页面
4. 保存到docs/index.html（GitHub Pages部署）
"""

import json
import sys
from datetime import datetime
from pathlib import Path

# 修复Windows命令行的中文编码问题
if sys.stdout.encoding != 'utf-8':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# 导入自己写的模块
from news_fetcher import fetch_news_for_topic, NewsItem
from html_generator import generate_complete_html

# ============================================================================
# 工具函数：加载配置
# ============================================================================
def load_topics_config(config_path):
    """
    读取topics.json，返回话题列表和全局配置

    参数：
        config_path: topics.json的路径

    返回：
        (topics列表, 全局config字典)
    """
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data.get('topics', []), data.get('config', {})
    except FileNotFoundError:
        print(f"❌ 错误：找不到配置文件 {config_path}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"❌ 错误：配置文件格式不正确")
        sys.exit(1)


# ============================================================================
# 功能函数：抓取新闻
# ============================================================================
def fetch_news(topic_name, rss_feeds, keywords):
    """
    根据话题配置和关键词从RSS源抓取新闻

    参数：
        topic_name: 话题名称（比如"RWA现实资产代币化"）
        rss_feeds: RSS源URL列表
        keywords: 关键词列表

    返回：
        NewsItem对象列表
    """
    # 调用news_fetcher模块的抓取函数
    # 这里的抽象很清晰：
    # - main.py负责流程协调
    # - news_fetcher.py负责具体的RSS抓取和关键词过滤
    news_items = fetch_news_for_topic(
        topic_name=topic_name,
        rss_feeds=rss_feeds,
        keywords=keywords,
        max_results=5  # 每个话题最多显示5条新闻
    )

    return news_items


# ============================================================================
# 功能函数：生成HTML页面
# ============================================================================
def generate_html(topics_with_news, config):
    """
    根据新闻数据生成HTML页面

    参数：
        topics_with_news: 每个话题及其新闻的字典
        config: 全局配置

    返回：
        HTML字符串
    """
    # 调用html_generator模块生成完整HTML
    # 这里的抽象很清晰：
    # - main.py: 流程协调
    # - news_fetcher.py: 新闻抓取
    # - html_generator.py: 页面生成
    html_content = generate_complete_html(topics_with_news)
    return html_content


# ============================================================================
# 主程序
# ============================================================================
def main():
    """主函数，协调整个流程"""

    print("=" * 60)
    print("🚀 Daily Brief 启动")
    print("=" * 60)

    # 获取项目根目录（方便不同目录下调用）
    script_dir = Path(__file__).parent
    config_path = script_dir / 'topics.json'

    # 步骤1：加载配置
    print("\n📖 步骤1：加载配置...")
    topics, config = load_topics_config(config_path)
    print(f"✅ 成功加载 {len(topics)} 个话题：")
    for topic in topics:
        print(f"   - {topic['name']}")

    # 步骤2：抓取新闻
    print("\n📰 步骤2：抓取新闻...")
    topics_with_news = {}
    for topic in topics:
        # 从话题配置中获取RSS源列表（如果存在）
        rss_feeds = topic.get('rss_feeds', [])

        if not rss_feeds:
            print(f"   ⚠️  {topic['name']}: 未配置RSS源，跳过")
            news = []
        else:
            print(f"   📡 {topic['name']}:")
            # 调用抓取函数
            news = fetch_news(
                topic_name=topic['name'],
                rss_feeds=rss_feeds,
                keywords=topic['keywords']
            )

        topics_with_news[topic['id']] = {
            'name': topic['name'],
            'news': news,
            'keywords': topic['keywords'],
            'focus': topic.get('focus', [])
        }
        print(f"      ✅ {topic['name']}: {len(news)}条新闻")

    # 步骤3：生成HTML
    print("\n🎨 步骤3：生成HTML...")
    html_content = generate_html(topics_with_news, config)

    # 步骤4：保存文件
    print("\n💾 步骤4：保存到文件...")
    output_path = script_dir.parent / 'docs' / 'index.html'
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"✅ 成功保存到 {output_path}")

    print("\n" + "=" * 60)
    print("✨ 完成！生成的页面可在以下位置查看：")
    print(f"   {output_path}")
    print("=" * 60)


if __name__ == '__main__':
    main()
