# 尼康镜头管理系统

一个基于 Vue 3 + FastAPI 的镜头信息管理应用，支持镜头的增删改查操作。

## 功能特性

- ✅ 查看镜头列表（名称、厂商、焦距、价格、发布日期）
- ✅ 添加新镜头
- ✅ 删除镜头
- ✅ 修改镜头信息
- ✅ 前后端分离架构
- ✅ RESTful API 接口

## 技术栈

### 前端
- Vue 3（组合式 API）
- Vite（构建工具）
- Axios（HTTP 请求）

### 后端
- Python FastAPI
- SQLite（数据存储）
- Pydantic（数据校验）

## 项目结构

```
front/
├── vue-project/
│   ├── public/
│   │   └── favicon.ico
│   ├── src/
│   │   ├── api/
│   │   │   └── lenses.js          # API 请求封装
│   │   ├── App.vue                 # 主组件
│   │   └── main.js                 # 入口文件
│   ├── index.html                  # 入口 HTML
│   ├── vite.config.js              # Vite 配置
│   ├── package.json                # 依赖配置
│   └── jsconfig.json               # JS 配置
```

## 使用方法

### 环境要求

- Node.js 16+
- Python 3.10+

### 启动后端

```bash
cd backend/backend
pip install -r requirements.txt
python main.py
```

后端服务将在 `http://localhost:8000` 启动，API 文档可访问 `http://localhost:8000/docs`。

### 启动前端

```bash
cd front/vue-project
npm install
npm run dev
```

前端开发服务器将在 `http://localhost:5173` 启动。

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /lenses | 获取镜头列表 |
| POST | /lenses | 添加镜头 |
| GET | /lenses/{id} | 获取单个镜头 |
| PUT | /lenses/{id} | 修改镜头信息 |
| DELETE | /lenses/{id} | 删除镜头 |

## 数据模型

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键，自增 |
| name | TEXT | 镜头名称 |
| manufacturer | TEXT | 厂商 |
| focal_length | TEXT | 焦距 |
| release_date | TEXT | 发布日期 |
| price | REAL | 价格 |

## ai介入说明
- 使用ai对项目界面css代码进行优化
- 使用ai生成README文件
