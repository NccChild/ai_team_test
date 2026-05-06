# AI Team Task Platform 后端项目
基于 FastAPI + SQLAlchemy + MySQL 8.0 开发，支持 Docker 一键部署，可直接上传 GitHub（安全无密码泄露）。

## 项目介绍
- 核心功能：AI团队任务管理后端基础框架（含数据库配置、ORM封装、接口示例）
- 技术栈：FastAPI + SQLAlchemy + MySQL 8.0 + Docker
- 部署方式：Docker Compose 一键启动（MySQL + 后端）
- 安全适配：密码通过环境变量管理，不上传GitHub，避免泄露

## 快速部署（Docker方式，推荐）
### 前提条件
1. 安装 Docker 和 Docker Compose（版本要求：Docker ≥ 20.10，Docker Compose ≥ 2.10）
2. 确保宿主机 3306（MySQL）、8000（后端）端口未被占用

### 部署步骤（仅3步）
#### 步骤1：下载项目并解压
将项目压缩包解压，进入解压后的根目录（ai-team-task-platform）。

#### 步骤2：配置环境变量
1. 复制根目录的 `.env.example` 文件，重命名为 `.env`
2. 编辑 `.env` 文件，修改以下密码（建议设置复杂密码）：
   - MYSQL_ROOT_PASSWORD：MySQL root用户密码
   - MYSQL_PASSWORD：ai_team_user 用户密码（独立数据库用户）
   - 其他配置无需修改（默认适配Docker部署）

#### 步骤3：一键启动服务
在项目根目录执行以下命令，启动 MySQL 和 后端服务：
```bash
docker-compose up -d
```
- 启动成功后，查看后端日志（确认无报错）：
  ```bash
  docker-compose logs -f backend
  ```
- 停止服务（如需）：
  ```bash
  docker-compose down
  ```
- 停止服务并删除数据卷（如需重置，谨慎使用）：
  ```bash
  docker-compose down -v
  ```

### 测试部署是否成功
访问以下地址，若返回正常信息，则部署成功：
```
http://localhost:8000
```
返回示例：
```json
{"message": "AI团队任务平台后端运行正常", "db_connected": true}
```

## 手动部署（非Docker，可选）
### 前提条件
1. 安装 Python 3.10+、MySQL 8.0
2. 手动执行 MySQL 初始化 SQL（创建数据库、用户、授权）

### 部署步骤
1. 安装依赖：
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
2. 编辑 `.env` 文件，修改 MYSQL_HOST 为 127.0.0.1
3. 初始化数据库：
   ```bash
   python backend/database.py
   ```
4. 启动后端：
   ```bash
   python backend/main.py
   ```

## 上传 GitHub 步骤（安全无密码泄露）
### 前提条件
1. 注册 GitHub 账号，创建一个新仓库（如 ai-team-task-platform）
2. 本地安装 Git

### 上传步骤
1. 进入项目根目录，初始化 Git 仓库：
   ```bash
   git init
   ```
2. 添加所有文件（.env 已被 .gitignore 忽略，不会上传）：
   ```bash
   git add .
   ```
3. 提交代码：
   ```bash
   git commit -m "feat: 初始化AI团队任务平台后端（Docker+MySQL+FastAPI）"
   ```
4. 关联 GitHub 仓库（替换为你的仓库地址）：
   ```bash
   git remote add origin https://github.com/你的GitHub用户名/你的仓库名.git
   ```
5. 推送代码到 GitHub：
   ```bash
   git branch -M main
   git push -u origin main
   ```

### 他人克隆项目后如何运行
1. 克隆仓库：
   ```bash
   git clone https://github.com/你的GitHub用户名/你的仓库名.git
   ```
2. 进入项目根目录，复制 `.env.example` 为 `.env`，并修改密码
3. 执行 `docker-compose up -d` 即可启动，无需额外配置

## 项目结构说明
```
ai-team-task-platform/
├── .gitignore               # GitHub忽略文件（密码、缓存等不上传）
├── docker-compose.yml       # Docker一键启动配置
├── .env                     # 环境变量（本地密码配置，不上传）
├── .env.example             # 环境变量模板（上传GitHub，供他人参考）
├── README.md                # 部署说明文档
└── backend/
    ├── Dockerfile           # 后端Docker构建文件
    ├── config.py            # 核心配置（从环境变量读取）
    ├── database.py          # SQLAlchemy封装（引擎、会话、初始化）
    ├── main.py              # 后端入口（FastAPI，测试接口）
    ├── models.py            # ORM模型示例（用户表，可扩展）
    └── requirements.txt     # 项目依赖清单
```

## 常见问题解决
1. 端口占用报错：
   - 检查 3306、8000 端口是否被其他程序占用，关闭占用程序后重新启动
   - 可修改 docker-compose.yml 中的端口映射（如 3307:3306）

2. MySQL 连接失败：
   - 确认 .env 中 MYSQL_HOST 为 mysql（Docker部署），手动部署为 127.0.0.1
   - 确认 .env 中的密码与 MySQL 初始化密码一致
   - 查看 MySQL 日志：`docker-compose logs -f mysql`

3. 后端启动失败（依赖缺失）：
   - 确认 Docker 构建时依赖已安装，可重新构建：`docker-compose build backend`

## 扩展说明
- ORM 模型扩展：在 backend/models.py 中添加新的表模型，重启服务后自动创建表
- 接口扩展：在 backend/main.py 中添加 FastAPI 接口，访问 http://localhost:8000/docs 查看接口文档
- 生产环境优化：可修改 config.py 中的数据库连接池配置，调整 pool_size、max_overflow 等参数