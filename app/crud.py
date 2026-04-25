"""
数据库CRUD操作
"""
from sqlalchemy.orm import Session
from sqlalchemy import desc, and_
from sqlalchemy.dialects.postgresql import insert
from datetime import datetime, timedelta
from typing import List, Optional
from app.models import HotTopic
from app.schemas import HotTopicCreate


def create_hot_topic(db: Session, hot_topic: HotTopicCreate) -> HotTopic:
    """创建热点话题"""
    db_topic = HotTopic(**hot_topic.model_dump())
    db.add(db_topic)
    db.commit()
    db.refresh(db_topic)
    return db_topic


def bulk_create_hot_topics(db: Session, hot_topics: List[HotTopicCreate]) -> int:
    """
    批量创建热点话题，自动忽略重复数据

    使用 PostgreSQL 的 ON CONFLICT DO NOTHING 来处理重复数据
    """
    if not hot_topics:
        return 0

    # 转换为字典列表
    values = [topic.model_dump() for topic in hot_topics]

    # 使用 PostgreSQL 的 insert with on_conflict_do_nothing
    stmt = insert(HotTopic).values(values)
    stmt = stmt.on_conflict_do_nothing(
        index_elements=['platform', 'topic_id', 'crawled_at']
    )

    result = db.execute(stmt)
    db.commit()

    # 返回实际插入的行数
    return result.rowcount


def get_latest_hot_topics(
    db: Session,
    platform: str,
    limit: int = 50
) -> List[HotTopic]:
    """获取指定平台最新的热点话题"""
    # 先获取最新的抓取时间
    latest_crawl = db.query(HotTopic.crawled_at).filter(
        HotTopic.platform == platform
    ).order_by(desc(HotTopic.crawled_at)).first()

    if not latest_crawl:
        return []

    # 获取该时间的所有热点
    return db.query(HotTopic).filter(
        and_(
            HotTopic.platform == platform,
            HotTopic.crawled_at == latest_crawl[0]
        )
    ).order_by(HotTopic.rank).limit(limit).all()


def get_hot_topics_by_time_range(
    db: Session,
    platform: str,
    start_time: datetime,
    end_time: datetime,
    limit: int = 100
) -> List[HotTopic]:
    """获取指定时间范围内的热点话题"""
    return db.query(HotTopic).filter(
        and_(
            HotTopic.platform == platform,
            HotTopic.crawled_at >= start_time,
            HotTopic.crawled_at <= end_time
        )
    ).order_by(desc(HotTopic.crawled_at), HotTopic.rank).limit(limit).all()


def get_all_platforms_latest(db: Session, platforms: List[str]) -> dict:
    """获取所有平台的最新热点"""
    result = {}
    for platform in platforms:
        topics = get_latest_hot_topics(db, platform, limit=20)
        if topics:
            result[platform] = topics
    return result


def delete_old_records(db: Session, days: int = 30) -> int:
    """删除指定天数之前的记录"""
    cutoff_date = datetime.now() - timedelta(days=days)
    deleted = db.query(HotTopic).filter(
        HotTopic.crawled_at < cutoff_date
    ).delete()
    db.commit()
    return deleted
