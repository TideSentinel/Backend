"""
定时任务调度器
"""
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from datetime import datetime
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.tasks.crawlers import CrawlerManager
from app.crud import bulk_create_hot_topics
from config import settings


class CrawlerScheduler:
    """爬虫调度器"""

    def __init__(self):
        self.scheduler = BackgroundScheduler(timezone="Asia/Shanghai")
        self.platforms = settings.SUPPORTED_PLATFORMS

    def crawl_all_platforms(self):
        """执行所有平台的爬虫任务"""
        print(f"\n{'='*50}")
        print(f"开始执行爬虫任务: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*50}")

        db: Session = SessionLocal()
        try:
            for platform in self.platforms:
                self._crawl_single_platform(db, platform)
        finally:
            db.close()

        print(f"{'='*50}")
        print(f"爬虫任务执行完成: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*50}\n")

    def _crawl_single_platform(self, db: Session, platform: str):
        """执行单个平台的爬虫任务"""
        try:
            print(f"正在抓取 {platform}...")

            # 抓取并转换数据
            topics = CrawlerManager.fetch_and_convert(platform)

            if not topics:
                print(f"{platform} 未获取到数据")
                return

            # 批量保存到数据库
            count = bulk_create_hot_topics(db, topics)
            print(f"{platform} 成功保存 {count} 条数据")

        except Exception as e:
            print(f"{platform} 任务执行失败: {e}")
            db.rollback()

    def start(self):
        """启动调度器"""
        # 添加定时任务
        self.scheduler.add_job(
            func=self.crawl_all_platforms,
            trigger=IntervalTrigger(minutes=settings.CRAWLER_INTERVAL_MINUTES),
            id="crawl_all_platforms",
            name="抓取所有平台热点",
            replace_existing=True
        )

        # 启动时立即执行一次
        self.scheduler.add_job(
            func=self.crawl_all_platforms,
            trigger="date",
            id="crawl_on_startup",
            name="启动时抓取"
        )

        self.scheduler.start()
        print(f"定时任务已启动，每 {settings.CRAWLER_INTERVAL_MINUTES} 分钟执行一次")

    def shutdown(self):
        """关闭调度器"""
        self.scheduler.shutdown()
        print("定时任务已关闭")


# 全局调度器实例
crawler_scheduler = CrawlerScheduler()
