from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

# 从配置文件导入应用配置
from config import APP_NAME, APP_HOST, APP_PORT
# 从数据库封装导入会话依赖和初始化函数
from database import get_db, init_db

# 创建FastAPI应用实例
app = FastAPI(
    title=APP_NAME,
    description="AI Team Task Platform 后端接口文档",
    version="1.0.0"
)

# 后端启动时，自动执行数据库初始化（创建所有表）
@app.on_event("startup")
def startup_event():
    init_db()

# 测试接口（用于验证后端和数据库是否正常连接）
@app.get("/", summary="测试接口", description="访问此接口，验证后端运行正常且数据库连接成功")
def root(db: Session = Depends(get_db)):
    return {
        "message": "AI团队任务平台后端运行正常",
        "app_name": APP_NAME,
        "db_connected": db.is_active()  # 验证数据库连接状态
    }

# 启动后端服务（直接运行此文件即可启动）
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=APP_HOST,
        port=APP_PORT,
        reload=True  # 开发环境开启自动重载，生产环境可关闭
    )   