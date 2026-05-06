from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.sql import func
from database import Base

# 用户表示例（可根据需求扩展其他表）
class User(Base):
    __tablename__ = "users"  # 数据库表名

    # 主键ID
    id = Column(Integer, primary_key=True, index=True, comment="用户ID")
    # 用户名（唯一）
    username = Column(String(50), unique=True, index=True, comment="用户名")
    # 邮箱（唯一）
    email = Column(String(100), unique=True, index=True, comment="用户邮箱")
    # 密码（实际开发中需加密存储，此处仅为示例）
    password = Column(String(100), comment="用户密码（加密存储）")
    # 是否激活
    is_active = Column(Boolean, default=True, comment="是否激活")
    # 创建时间（自动生成）
    create_time = Column(DateTime, default=func.now(), comment="创建时间")
    # 更新时间（自动更新）
    update_time = Column(DateTime, default=func.now(), onupdate=func.now(), comment="更新时间")

# 任务表示例（可扩展）
class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True, comment="任务ID")
    title = Column(String(100), index=True, comment="任务标题")
    content = Column(String(500), comment="任务内容")
    user_id = Column(Integer, index=True, comment="关联用户ID")
    is_completed = Column(Boolean, default=False, comment="是否完成")
    create_time = Column(DateTime, default=func.now(), comment="创建时间")
    update_time = Column(DateTime, default=func.now(), onupdate=func.now(), comment="更新时间")