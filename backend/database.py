from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 从配置文件导入数据库相关配置
from config import DATABASE_URL, DB_ECHO, DB_POOL_SIZE, DB_MAX_OVERFLOW, DB_POOL_RECYCLE

# 创建数据库引擎（适配MySQL 8.0，带连接池优化）
engine = create_engine(
    DATABASE_URL,
    echo=DB_ECHO,                # 是否打印SQL语句
    pool_size=DB_POOL_SIZE,      # 连接池大小
    max_overflow=DB_MAX_OVERFLOW,# 最大溢出连接数
    pool_recycle=DB_POOL_RECYCLE,# 连接回收时间（秒）
    pool_pre_ping=True           # 自动检查连接有效性，防止连接断开（关键优化）
)

# 创建会话工厂（用于创建数据库会话）
SessionLocal = sessionmaker(
    autocommit=False,  # 关闭自动提交，需手动commit
    autoflush=False,   # 关闭自动刷新，避免不必要的SQL执行
    bind=engine        # 绑定数据库引擎
)

# ORM 模型基类（所有表模型都要继承此类）
Base = declarative_base()

# 数据库依赖项（FastAPI专用，用于接口中获取数据库会话）
def get_db():
    db = SessionLocal()
    try:
        yield db  # 生成会话，供接口使用
    finally:
        db.close()  # 接口结束后，关闭会话，释放连接

# 数据库初始化函数（创建所有表）
def init_db():
    """
    启动后端时自动执行，创建所有ORM模型对应的数据库表
    无需手动执行SQL，SQLAlchemy自动生成表结构
    """
    Base.metadata.create_all(bind=engine)
    print("✅ 数据库表初始化完成（所有ORM模型对应的表已创建）")