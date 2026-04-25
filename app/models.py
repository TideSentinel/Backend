"""
数据库模型
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Index, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from datetime import datetime
from app.database import Base


class HotTopic(Base):
    """热点话题表"""
    __tablename__ = "hot_topics"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    platform = Column(String(50), nullable=False, comment="平台名称")
    topic_id = Column(String(255), nullable=False, comment="平台内的话题ID")
    title = Column(Text, nullable=False, comment="话题标题")
    url = Column(Text, nullable=False, comment="话题链接")
    mobile_url = Column(Text, nullable=True, comment="移动端链接")
    extra = Column(JSONB, nullable=True, comment="额外信息(JSON格式)")
    rank = Column(Integer, nullable=True, comment="排名")
    crawled_at = Column(DateTime, nullable=False, comment="抓取时间")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")

    # 唯一约束：同一平台同一话题同一抓取时间只能有一条记录
    __table_args__ = (
        UniqueConstraint('platform', 'topic_id', 'crawled_at', name='uix_platform_topic_time'),
        Index('idx_platform_crawled', 'platform', 'crawled_at'),
        Index('idx_crawled_at', 'crawled_at'),
        Index('idx_extra', 'extra', postgresql_using='gin'),
    )

    def __repr__(self):
        return f"<HotTopic(platform={self.platform}, title={self.title[:20]})>"
