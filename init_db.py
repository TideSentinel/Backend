"""
数据库初始化脚本
"""
from app.database import engine, Base
from app.models import HotTopic


def init_db():
    """初始化数据库表"""
    print("正在创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("数据库表创建完成！")


def drop_db():
    """删除所有数据库表"""
    print("警告：即将删除所有数据库表！")
    confirm = input("确认删除？(yes/no): ")
    if confirm.lower() == "yes":
        Base.metadata.drop_all(bind=engine)
        print("数据库表已删除！")
    else:
        print("操作已取消")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "drop":
        drop_db()
    else:
        init_db()
