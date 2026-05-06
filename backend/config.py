import os
from dotenv import load_dotenv

# 加载根目录的.env环境变量文件（Docker部署时路径正确）
load_dotenv(dotenv_path="../.env")

# 应用基础配置
APP_NAME = "AI Team Task Platform"
APP_HOST = os.getenv("APP_HOST", "0.0.0.0")  # 从环境变量读取，默认0.0.0.0
APP_PORT = int(os.getenv("APP_PORT", 8000))  # 端口转为整数，默认8000

# MySQL 数据库配置（全部从环境变量读取，安全无硬编码）
MYSQL_HOST = os.getenv("MYSQL_HOST", "127.0.0.1")
MYSQL_PORT = 3306  # MySQL默认端口，无需修改
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")

# SQLAlchemy 数据库连接 URL（拼接参数，适配MySQL 8.0）
DATABASE_URL = (
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}?charset=utf8mb4"
)

# 数据库连接池配置（生产级优化，避免连接泄露）
DB_POOL_SIZE = 10           # 连接池默认大小
DB_MAX_OVERFLOW = 20        # 最大溢出连接数（峰值时可临时增加）
DB_POOL_RECYCLE = 3600      # 连接回收时间（1小时，防止连接失效）
DB_ECHO = False             # 关闭SQL打印（生产环境关闭，调试时可设为True）