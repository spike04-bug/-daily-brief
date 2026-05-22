#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
新闻抓取模块

负责：
1. 从RSS源获取原始新闻数据
2. 根据关键词过滤新闻
3. 标准化新闻格式
"""

import io
import sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional
import re

# 依赖库检查和导入
try:
    import feedparser
except ImportError as e:
    print("❌ 缺少feedparser库，请运行：pip install feedparser")
    print("   或在项目根目录运行：pip install -r requirements.txt")
    print(f"   错误详情：{e}")
    exit(1)


# ============================================================================
# 数据类：定义新闻结构
# ============================================================================
@dataclass
class NewsItem:
    """
    新闻项数据结构

    属性：
        title: 新闻标题
        url: 链接
        source: 来源网站
        published: 发布时间（字符串）
        summary: 摘要/描述
        matched_keywords: 匹配到的关键词列表（用于追踪为什么这条新闻被选中）
    """
    title: str
    url: str
    source: str
    published: str
    summary: str
    matched_keywords: List[str]


# ============================================================================
# 工具函数：从RSS源解析新闻
# ============================================================================
def fetch_rss_feed(feed_url: str) -> List[dict]:
    """
    从单个RSS源获取文章列表

    参数：
        feed_url: RSS feed的URL

    返回：
        解析后的文章列表（每个是dict，包含title/link/published/summary等）
    """
    try:
        # 用feedparser库解析RSS URL
        feed = feedparser.parse(feed_url)

        # 检查是否成功解析
        if feed.bozo:
            print(f"   ⚠️  RSS解析警告 ({feed_url})：{feed.bozo_exception}")

        # 提取所有条目（文章）
        entries = feed.get('entries', [])
        return list(entries)

    except Exception as e:
        print(f"   ❌ 获取RSS源失败 ({feed_url})：{e}")
        return []


def extract_text_from_html(html_text: str, max_length: int = 200) -> str:
    """
    从HTML中提取纯文本（简单实现）

    参数：
        html_text: 包含HTML标签的文本
        max_length: 最大长度

    返回：
        纯文本（去掉HTML标签，限制长度）
    """
    # 去掉常见HTML标签
    text = re.sub(r'<[^>]+>', '', html_text)
    # 去掉多余空白
    text = re.sub(r'\s+', ' ', text).strip()
    # 限制长度
    return text[:max_length] + ('...' if len(text) > max_length else '')


def match_keywords(text: str, keywords: List[str]) -> List[str]:
    """
    检查文本中是否包含关键词

    参数：
        text: 要检查的文本（标题+摘要）
        keywords: 关键词列表

    返回：
        匹配到的关键词列表
    """
    # 转为小写以支持不同大小写
    text_lower = text.lower()
    matched = []

    for keyword in keywords:
        # 如果文本中找到关键词，就记录下来
        if keyword.lower() in text_lower:
            matched.append(keyword)

    return matched


# ============================================================================
# 主函数：根据话题配置抓取和过滤新闻
# ============================================================================
def fetch_news_for_topic(
    topic_name: str,
    rss_feeds: List[str],
    keywords: List[str],
    max_results: int = 10
) -> List[NewsItem]:
    """
    为一个话题抓取新闻

    流程：
    1. 遍历该话题的所有RSS源
    2. 收集所有文章
    3. 根据关键词过滤
    4. 返回标准化的新闻列表

    参数：
        topic_name: 话题名称（用于识别来源）
        rss_feeds: RSS源URL列表
        keywords: 关键词列表
        max_results: 最多返回几条新闻

    返回：
        NewsItem对象列表
    """
    all_articles = []

    # 第1步：从所有RSS源获取文章
    print(f"      📡 正在从 {len(rss_feeds)} 个RSS源抓取...")
    for feed_url in rss_feeds:
        entries = fetch_rss_feed(feed_url)
        all_articles.extend(entries)
        print(f"         ✓ {feed_url}：获取 {len(entries)} 篇文章")

    print(f"      📊 总共获取 {len(all_articles)} 篇文章，开始过滤...")

    # 第2步：过滤和排序
    matched_news = []

    for entry in all_articles:
        # 提取标题和摘要
        title = entry.get('title', '无标题')
        summary = entry.get('summary', entry.get('description', ''))
        summary = extract_text_from_html(summary)

        # 合并标题+摘要进行关键词匹配
        combined_text = f"{title} {summary}"
        matched_keywords = match_keywords(combined_text, keywords)

        # 只保留匹配到关键词的新闻
        if matched_keywords:
            news_item = NewsItem(
                title=title,
                url=entry.get('link', '#'),
                source=topic_name,  # 这里用话题名作为来源（后续可优化）
                published=entry.get('published', ''),
                summary=summary,
                matched_keywords=matched_keywords
            )
            matched_news.append(news_item)

    # 按发布时间排序（新的在前面）
    # 注意：这里简单排序，真实数据可能需要更复杂的时间解析
    matched_news.sort(
        key=lambda x: x.published,
        reverse=True
    )

    print(f"      ✨ 过滤后：{len(matched_news)} 篇与关键词匹配，取前 {max_results} 篇")

    # 第3步：限制结果数量
    return matched_news[:max_results]


if __name__ == '__main__':
    # 测试代码：直接运行这个模块时，测试RSS抓取
    print("🧪 测试RSS解析...\n")

    # 测试数据
    test_feeds = [
        "https://www.coindesk.com/arc/outboundfeeds/rss.xml"
    ]
    test_keywords = ["bitcoin", "cryptocurrency"]

    news = fetch_news_for_topic(
        topic_name="Test Topic",
        rss_feeds=test_feeds,
        keywords=test_keywords,
        max_results=3
    )

    print(f"\n✅ 获取了 {len(news)} 条新闻：")
    for i, item in enumerate(news, 1):
        print(f"\n{i}. {item.title}")
        print(f"   📌 匹配关键词：{', '.join(item.matched_keywords)}")
        print(f"   🔗 {item.url}")
