"""
爬虫任务封装
"""
import sys
import importlib
from datetime import datetime
from typing import List, Dict, Any
from app.schemas import HotTopicCreate


class CrawlerManager:
    """爬虫管理器"""

    # 平台与爬虫模块的映射
    PLATFORM_MODULES = {
        "weibo": ("spider.weibo.hot", "fetch_weibo_hot_search"),
        "zhihu": ("spider.zhihu.hot", "fetch_zhihu_hot"),
        "douyin": ("spider.douyin.hot", "fetch_douyin_hot"),
        "baidu": ("spider.baidu.hot", "fetch_baidu_hot"),
        "douban": ("spider.douban.hot", "fetch_douban_hot_movies"),
        "hupu": ("spider.hupu.hot", "fetch_hupu_hot"),
        "ifeng": ("spider.ifeng.hot", "fetch_ifeng_hot"),
        "kuaishou": ("spider.kuaishou.hot", "fetch_kuaishou_hot"),
        "thepaper": ("spider.thepaper.hot", "fetch_thepaper_hot"),
        "tieba": ("spider.tieba.hot", "fetch_tieba_hot"),
        "toutiao": ("spider.toutiao.hot", "fetch_toutiao_hot"),
        "reddit": ("spider.reddit.hot", "fetch_reddit_hot"),
    }

    @classmethod
    def fetch_platform_hot(cls, platform: str) -> List[Dict[str, Any]]:
        """
        抓取指定平台的热点数据

        Args:
            platform: 平台名称

        Returns:
            热点数据列表
        """
        module_path = cls.PLATFORM_MODULES.get(platform)
        if not module_path:
            print(f"不支持的平台: {platform}")
            return []

        try:
            # 动态导入爬虫模块
            module_name, func_name = module_path
            module = importlib.import_module(module_name)

            if not hasattr(module, func_name):
                print(f"模块 {module_name} 中未找到函数 {func_name}")
                return []

            fetch_func = getattr(module, func_name)
            data = fetch_func()

            print(f"成功抓取 {platform} 热点数据: {len(data)} 条")
            return data

        except Exception as e:
            print(f"抓取 {platform} 失败: {e}")
            return []

    @classmethod
    def convert_to_schema(
        cls,
        platform: str,
        raw_data: List[Dict[str, Any]],
        crawled_at: datetime
    ) -> List[HotTopicCreate]:
        """
        将爬虫原始数据转换为数据库模型

        Args:
            platform: 平台名称
            raw_data: 原始数据
            crawled_at: 抓取时间

        Returns:
            HotTopicCreate对象列表
        """
        topics = []
        for idx, item in enumerate(raw_data, start=1):
            try:
                # 确保 topic_id 是字符串类型
                topic_id = item.get("id", "")
                if not isinstance(topic_id, str):
                    topic_id = str(topic_id)

                topic = HotTopicCreate(
                    platform=platform,
                    topic_id=topic_id,
                    title=item.get("title", ""),
                    url=item.get("url", ""),
                    mobile_url=item.get("mobileUrl"),
                    extra=item.get("extra"),
                    rank=idx,
                    crawled_at=crawled_at
                )
                topics.append(topic)
            except Exception as e:
                print(f"转换数据失败 [{platform}]: {e}, 数据: {item}")
                continue

        return topics

    @classmethod
    def fetch_and_convert(cls, platform: str) -> List[HotTopicCreate]:
        """
        抓取并转换数据

        Args:
            platform: 平台名称

        Returns:
            HotTopicCreate对象列表
        """
        raw_data = cls.fetch_platform_hot(platform)
        if not raw_data:
            return []

        crawled_at = datetime.now()
        return cls.convert_to_schema(platform, raw_data, crawled_at)
