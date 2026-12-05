# fastapi-user-center

一个可运行的用户中心服务：注册、登录、JWT 鉴权、角色权限、接口测试与容器化。

> 个人练习项目。做这个的目的是补齐后端岗位最基础的几块：鉴权、密码存储、接口测试、容器部署。

## 功能

| 模块 | 说明 |
|---|---|
| 注册 | 用户名 + 密码，bcrypt 加盐哈希后入库 |
| 登录 | 校验密码，签发 JWT（含过期时间） |
| 鉴权 | 通过 `Authorization: Bearer <token>` 获取当前用户 |
| 权限 | 基于角色的访问控制（user / admin） |
| 测试 | pytest 覆盖注册、登录、重复注册、错误密码、无 token 访问 |
| 部署 | Dockerfile + docker-compose |

## 技术栈

FastAPI · SQLAlchemy · SQLite · python-jose（JWT）· passlib[bcrypt] · pytest · Docker

## 接口

| 方法 | 路径 | 说明 | 是否需要 token |
|---|---|---|---|
| POST | /api/auth/register | 注册 | 否 |
| POST | /api/auth/login | 登录，返回 access_token | 否 |
| GET | /api/users/me | 当前用户信息 | 是 |
| GET | /api/users | 用户列表 | 是（仅 admin） |

## 本地运行

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

启动后访问 `http://127.0.0.1:8000/docs` 查看 Swagger 文档。

## Docker 运行

```bash
docker build -t user-center .
docker run -p 8000:8000 user-center
```

## 测试

```bash
pytest -v
```

## 设计说明

- **密码**：用 bcrypt 加盐哈希，不使用裸 SHA-256；数据库只存 hash，不存明文。
- **JWT**：token 里带 `sub`（用户 id）和 `exp`（过期时间），过期后需要重新登录。
- **权限**：用依赖注入 `require_admin` 统一校验，避免在每个接口里重复判断。
- **数据库**：SQLite 便于演示，换 MySQL/达梦只需改 `DATABASE_URL`。

## 待完成

- [ ] 刷新 token（refresh token）
- [ ] 登录失败次数限制
- [ ] 用户列表分页
- [ ] 补充 Redis 缓存会话
