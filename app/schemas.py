"""
Pydantic模型 - API请求和响应数据结构
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime


class HotTopicBase(BaseModel):
    """热点话题基础模型"""
    platform: str = Field(..., description="平台名称")
    topic_id: str = Field(..., description="话题ID")
    title: str = Field(..., description="话题标题")
    url: str = Field(..., description="话题链接")
    mobile_url: Optional[str] = Field(None, description="移动端链接")
    extra: Optional[Dict[str, Any]] = Field(None, description="额外信息")
    rank: Optional[int] = Field(None, description="排名")


class HotTopicCreate(HotTopicBase):
    """创建热点话题"""
    crawled_at: datetime = Field(..., description="抓取时间")


class HotTopicResponse(HotTopicBase):
    """热点话题响应"""
    id: int
    crawled_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True


class PlatformListResponse(BaseModel):
    """平台列表响应"""
    platforms: list[str] = Field(..., description="支持的平台列表")


class HotTopicListResponse(BaseModel):
    """热点列表响应"""
    platform: str = Field(..., description="平台名称")
    crawled_at: datetime = Field(..., description="抓取时间")
    total: int = Field(..., description="总数")
    data: list[HotTopicResponse] = Field(..., description="热点列表")
