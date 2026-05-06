# 基础镜像：Python 3.11-slim（轻量，适合生产环境）
FROM python:3.11-slim

# 设置工作目录（容器内）
WORKDIR /app

# 复制依赖清单，先安装依赖（利用Docker缓存，减少构建时间）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端所有代码到容器工作目录
COPY . .

# 容器启动命令（启动后端服务）
CMD ["python", "main.py"]