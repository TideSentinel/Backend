"""
热点相关API
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from app.database import get_db
from app.schemas import HotTopicResponse, HotTopicListResponse, PlatformListResponse
from app.crud import (
    get_latest_hot_topics,
    get_hot_topics_by_time_range,
    get_all_platforms_latest,
)
from config import settings


router = APIRouter(prefix="/hot", tags=["热点"])


@router.get("/platforms", response_model=PlatformListResponse)
async def get_platforms():
    """获取支持的平台列表"""
    return PlatformListResponse(platforms=settings.SUPPORTED_PLATFORMS)


@router.get("/{platform}", response_model=HotTopicListResponse)
async def get_platform_hot(
    platform: str,
    limit: int = Query(50, ge=1, le=100, description="返回数量"),
    db: Session = Depends(get_db),
):
    """获取指定平台最新热点"""
    if platform not in settings.SUPPORTED_PLATFORMS:
        raise HTTPException(status_code=404, detail=f"不支持的平台: {platform}")

    topics = get_latest_hot_topics(db, platform, limit)

    if not topics:
        raise HTTPException(status_code=404, detail=f"{platform} 暂无数据")

    return HotTopicListResponse(
        platform=platform,
        crawled_at=topics[0].crawled_at,
        total=len(topics),
        data=topics,
    )


@router.get("/{platform}/history", response_model=List[HotTopicResponse])
async def get_platform_history(
    platform: str,
    hours: int = Query(24, ge=1, le=168, description="查询最近N小时的数据"),
    limit: int = Query(100, ge=1, le=500, description="返回数量"),
    db: Session = Depends(get_db),
):
    """获取指定平台历史热点"""
    if platform not in settings.SUPPORTED_PLATFORMS:
        raise HTTPException(status_code=404, detail=f"不支持的平台: {platform}")

    end_time = datetime.now()
    start_time = end_time - timedelta(hours=hours)

    topics = get_hot_topics_by_time_range(db, platform, start_time, end_time, limit)

    if not topics:
        raise HTTPException(
            status_code=404, detail=f"{platform} 在指定时间范围内暂无数据"
        )

    return topics


@router.get("/all/latest")
async def get_all_latest(db: Session = Depends(get_db)):
    """获取所有平台最新热点"""
    result = get_all_platforms_latest(db, settings.SUPPORTED_PLATFORMS)

    if not result:
        raise HTTPException(status_code=404, detail="暂无数据")

    # 转换为响应格式
    response = {}
    for platform, topics in result.items():
        response[platform] = {
            "crawled_at": topics[0].crawled_at,
            "total": len(topics),
            "data": topics,
        }

    return response
