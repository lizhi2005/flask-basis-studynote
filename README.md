# Flask 基础学习笔记项目
# Flask 基础学习项目笔记

## 📁 项目结构
本项目是 Flask 框架的基础学习代码仓库，包含了从入门到进阶的各种练习脚本。

| 文件 | 内容简介 |
|------|---------|
| 📄 `v1.py - v6.py` | Flask 基础功能练习（路由、请求、响应、ORM 等） |
| 📄 `v7.py` | **Redis 实战**：使用 `redis-py` 操作 Redis 数据库（列表、哈希等） |
| 📄 `worker.py` | 异步任务/后台工作脚本（如 Celery 任务或定时任务） |

## 🚀 核心功能演示
### 1. Redis 操作 (`v7.py`)
演示了如何在 Python 中连接 Redis 并进行基本操作：
- 连接配置 (`host`, `port`, `encoding`)
- 列表操作 (`lpush`, `rpop`)
```python
import redis

# Redis 连接配置
REDIS_CONN_PARAMS = {
    "host": "localhost",
    "port": 6379,
    "encoding": "utf-8",
    "decode_responses": True  # 自动将字节解码为字符串
}

# 建立连接
conn = redis.Redis(**REDIS_CONN_PARAMS)

# 入队（添加任务到列表尾部）
conn.lpush("test_spider_task_list", "123")
conn.lpush("test_spider_task_list", "456")

# 出队（获取并移除列表尾部元素）
data = conn.rpop("test_spider_task_list")
print(data)

## 📖 项目介绍
本项目是 Flask 后端开发的入门学习实践，涵盖了 Flask 开发中最核心、最常用的功能，适合新手学习和参考。

## ✨ 核心功能
- ✅ **用户注册/登录系统**：密码加密存储 + JWT 身份认证
- ✅ **全局异常统一处理**：自定义业务异常、404/500 错误统一返回 JSON 格式
- ✅ **数据库操作封装**：pymysql 通用工具函数，防 SQL 注入，事务处理
- ✅ **接口规范**：统一返回格式（code + msg + data），前后端交互友好
- ✅ **安全实践**：参数校验、密码哈希、JWT 令牌保护

## 🛠️ 环境依赖
```bash
# 安装依赖
pip install -r requirements.txt
数据库准备
use bili;
create table if not exists bili.user(
id int primary key auto_increment,
token varchar(64) not null,
name varchar(64)
);
-- insert into user value(1,'786fafb8-c237-4d46-9fcb-56f844c424cf','沈棠'),(2,'00fa395d-2134-4dce-9ff0-7b95bc5e0bce','祁善'),(3,'f11fdc56-9864-4a58-86cf-6486c942dce9','林风'),(4,'5206d97a-8d91-403d-bfe1-9ae45d21efa4',
-- '公西仇'),(5,'916044b5-d69f-4933-9b22-00fd56768677','褚无晦');

insert into user (token, name) values 
('786fafb8-c237-4d46-9fcb-56f844c424cf', '沈棠'),
('00fa395d-2134-4dce-9ff0-7b95bc5e0bce', '祁善'),
('f11fdc56-9864-4a58-86cf-6486c942dce9', '林风'),
('5206d97a-8d91-403d-bfe1-9ae45d21efa4', '公西仇'),
('916044b5-d69f-4933-9b22-00fd56768677', '褚无晦');


truncate user;



CREATE DATABASE IF NOT EXISTS bili;
USE bili;

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
🚀 项目启动
确保本地 MySQL 服务已启动，数据库配置正确
运行项目：
python main.py
服务启动后，访问 http://127.0.0.1:5000 即可测试
接口	方法	说明	认证
/	GET	测试接口	无
/register	POST	用户注册	无
/login	POST	用户登录	无
/protected	GET	受保护接口	需要 JWT 令牌

接口请求示例
1. 注册接口 /register
请求体：
json
{
    "username": "testuser",
    "password": "123456"
}
返回：
json
{
    "code": 200,
    "msg": "注册成功"
}
2. 登录接口 /login
请求体：
json
{
    "username": "testuser",
    "password": "123456"
}
返回：
json
{
    "code": 200,
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
3. 受保护接口 /protected
请求头：
plaintext
Authorization: Bearer {access_token}
返回：
json
{
    "code": 200,
    "logged_in_as": "testuser",
    "msg": "访问成功"
}
核心知识点总结
1. 全局异常处理
统一捕获 404/500 错误，返回标准 JSON，避免前端报错
自定义 CustomError 异常，业务中直接 raise，无需重复写返回逻辑
符合 Python 「EAFP」编程风格，代码更简洁
2. 数据库操作
封装通用 connect_db 函数，统一处理连接、事务、异常、资源释放
使用参数化查询，彻底避免 SQL 注入风险
写操作必须 commit，出错必须 rollback，保证数据一致性
3. 安全实践
密码使用 generate_password_hash 不可逆加密存储
使用 JWT 令牌做身份认证，保护敏感接口
严格参数校验，避免非法请求
4. JWT 认证
@jwt_required() 装饰器快速实现接口保护
get_jwt_identity() 轻松获取当前登录用户
可配置令牌有效期，灵活控制登录状态
⚠️ 注意事项
生产环境务必修改 JWT_SECRET_KEY，切勿硬编码，建议使用环境变量管理
debug=True 仅开发环境使用，生产环境必须关闭
数据库密码请根据自己的环境修改，避免泄露
接口参数校验可以进一步完善，比如密码长度、用户名格式等
📌 学习路线参考
Flask 基础路由与请求处理
数据库操作与事务处理
密码安全与身份认证
全局异常与中间件
接口规范与前后端交互
后续可学习 SQLAlchemy ORM、Redis 缓存、Celery 异步任务等

Flask 基础核心（必掌握，对应必学 1-2 点）
1. 环境搭建与项目初始化
•环境安装：pip install flask，推荐使用虚拟环境（venv/conda）隔离依赖。
•最小应用示例：
python
from flask import Flask
app = Flask(__name__)  # 初始化Flask实例
# 路由定义
@app.route('/')
def index():
    return "Hello Flask!"
# 启动服务（仅开发环境）
if __name__ == '__main__':
    app.run(debug=True)  # debug=True开启热加载
•关键配置：app.run(host='0.0.0.0', port=5000, debug=True)，指定访问地址、端口、调试模式。
2. 路由与请求方法
•基础路由：通过@app.route()装饰器绑定 URL 与视图函数，支持动态参数。
python
# 无参数路由
@app.route('/user')
def user():
    return "用户中心"
# 动态参数路由（默认字符串，支持int/float/path）
@app.route('/user/<int:user_id>')
def user_detail(user_id):
    return f"用户ID：{user_id}"
•请求方法限制：通过methods参数指定 GET/POST 等请求，默认仅支持 GET。
python
from flask import request
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return "处理登录请求"
    else:
        return "返回登录页面"
3. 请求与响应（request/response）
•request 对象：获取请求参数、请求头、请求体等核心数据。
属性 / 方法	用途	示例
request.method	获取请求方法	if request.method == 'POST'
request.args	获取 GET 参数（字典）	request.args.get('name')
request.form	获取 POST 表单参数（字典）	request.form.get('pwd')
request.json	获取 JSON 请求体（需请求头Content-Type: application/json）	request.json.get('username')
request.headers	获取请求头	request.headers.get('Token')
•响应返回：支持字符串、元组（响应体，状态码，响应头）、JSON、make_response自定义响应。
python
from flask import jsonify, make_response
# 返回JSON（推荐，自动设置Content-Type）
@app.route('/json')
def get_json():
    return jsonify({"code": 200, "data": "success", "msg": "操作成功"})
# 自定义响应（状态码+响应头）
@app.route('/custom')
def custom_resp():
    resp = make_response("自定义响应", 404)
    resp.headers['X-Header'] = 'Flask'
    return resp
二、数据库交互（必掌握，对应必学 3 点）
Flask 需掌握原生 PyMySQL和ORM 框架 SQLAlchemy两种数据库操作方式，核心对接 MySQL。7
1. 连接 MySQL（PyMySQL 原生方式）
•安装依赖：pip install pymysql
•基础连接与 CRUD：
python
import pymysql
# 建立连接
conn = pymysql.connect(
    host='localhost',
    user='root',
    password='123456',
    database='test_db',
    charset='utf8mb4'
)
# 获取游标
cursor = conn.cursor(pymysql.cursors.DictCursor)  # DictCursor返回字典格式
# 执行查询
cursor.execute("SELECT * FROM user WHERE id=%s", (1,))
user = cursor.fetchone()  # 单条数据
users = cursor.fetchall()  # 多条数据
# 执行增删改（需提交事务）
cursor.execute("INSERT INTO user (name, age) VALUES (%s, %s)", ("张三", 20))
conn.commit()
# 关闭连接
cursor.close()
conn.close()
2. ORM 框架：Flask-SQLAlchemy
•安装依赖：pip install flask-sqlalchemy
•核心配置与模型定义：
python
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
# 数据库配置
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:123456@localhost:3306/test_db?charset=utf8mb4'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # 关闭修改追踪（减少开销）
db = SQLAlchemy(app)  # 初始化ORM实例
# 定义模型（类对应表，属性对应字段）
class User(db.Model):
    __tablename__ = 'user'  # 表名
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Integer)
    # 可选：重写初始化方法
    def __init__(self, name, age):
        self.name = name
        self.age = age
# 创建表（仅首次执行）
with app.app_context():
    db.create_all()
•ORM 常用操作：
python
# 新增
new_user = User(name="李四", age=25)
db.session.add(new_user)
db.session.commit()
# 查询
user = User.query.get(1)  # 按主键查
users = User.query.filter_by(name="张三").all()  # 条件查询
# 修改
user.age = 30
db.session.commit()
# 删除
db.session.delete(user)
db.session.commit()
# 分页查询
users = User.query.paginate(page=1, per_page=10, error_out=False)  # page页码，per_page每页条数
三、业务实战核心（对应必学 4-7 点，登录 / 注册 / JWT / 分页 / 搜索）
1. 注册、登录与密码加密
•密码加密：使用bcrypt/werkzeug的安全加密工具，禁止明文存储密码。
python
from werkzeug.security import generate_password_hash, check_password_hash
# 加密密码（注册时使用）
pwd = "123456"
hash_pwd = generate_password_hash(pwd, method='pbkdf2:sha256')  # 推荐加密方式
# 验证密码（登录时使用）
is_valid = check_password_hash(hash_pwd, "123456")  # 返回True/False
•登录逻辑：验证账号密码→生成登录凭证（JWT）→返回给前端。
2. JWT 鉴权（Flask-JWT-Extended）
JWT 是前后端分离鉴权的核心，需掌握生成 Token、验证 Token、获取当前用户。
•安装依赖：pip install flask-jwt-extended
•核心配置与使用： 
python
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
app = Flask(__name__)
# JWT配置
app.config['JWT_SECRET_KEY'] = 'your-secret-key-123456'  # 密钥（务必复杂，生产环境存环境变量）
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 3600  # Token有效期（秒）
jwt = JWTManager(app)
# 登录接口：生成Token
@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    # 验证账号密码（此处简化，实际查数据库）
    if username == "admin" and check_password_hash("加密后的密码", password):
        # 生成Token（可附加用户ID等信息）
        access_token = create_access_token(identity=username)
        return jsonify(access_token=access_token, code=200)
    return jsonify(msg="账号密码错误", code=401)
# 受保护接口：需携带Token访问
@app.route('/protected', methods=['GET'])
@jwt_required()  # 装饰器表示需要鉴权
def protected():
    current_user = get_jwt_identity()  # 获取Token中的身份信息
    return jsonify(logged_in_as=current_user, msg="访问成功")
3. 全局异常处理
统一捕获异常，返回标准化错误响应，提升接口健壮性。
python
from flask import jsonify
# 捕获404错误
@app.errorhandler(404)
def not_found(e):
    return jsonify(code=404, msg="接口不存在"), 404
# 捕获500错误
@app.errorhandler(500)
def server_error(e):
    return jsonify(code=500, msg="服务器内部错误"), 500
# 自定义异常捕获
class CustomError(Exception):
    pass
@app.errorhandler(CustomError)
def custom_error(e):
    return jsonify(code=400, msg=str(e)), 400
 Flask 全局异常处理 
全局异常处理 = 给整个项目装一个 “万能错误捕捉器”
不管项目哪里报错：
•接口不存在
•代码崩溃
•参数错误
•数据库异常
•你主动抛的业务错误
全部统一捕获 → 统一返回 JSON → 前端好处理、接口更健壮、更安全！

1. 第一段代码：捕获 404 错误（接口不存在）
python
@app.errorhandler(404)
def not_found(e):
    return jsonify(code=404, msg="接口不存在"), 404
作用
当用户访问一个你根本没写的接口时：
•不返回丑陋的默认 HTML 页面
•返回标准 JSON：{"code":404,"msg":"接口不存在"}
知识点
•404：HTTP 标准状态码 → 资源未找到
•@app.errorhandler(404)：监听所有 404 错误
•e：错误信息（可以不用，但必须写）

2. 第二段代码：捕获 500 错误（服务器崩溃）
python
@app.errorhandler(500)
def server_error(e):
    return jsonify(code=500, msg="服务器内部错误"), 500
作用
只要代码报错、崩溃、异常：
•数据库连不上
•变量未定义
•数组越界
•除零错误
不会暴露代码细节，只返回安全 JSON
知识点
•500：服务器内部错误
•这是后端兜底保护，防止项目直接炸掉
•不会泄露敏感信息

3. 第三段代码：自定义业务异常（最最重要！）
① 定义异常类
python
class CustomError(Exception):
    pass
•这是你自己创造的一种错误类型
•继承 Exception → 成为标准异常
•名字可以随便取：ApiError / BizError / MyError
② 监听这个异常
python
@app.errorhandler(CustomError)
def custom_error(e):
    return jsonify(code=400, msg=str(e)), 400
•只要项目里抛出 CustomError
•这里自动捕获
•返回统一 JSON
③ 你在业务里可以随便抛错误！
python
raise CustomError("用户名不能为空")
raise CustomError("密码错误")
raise CustomError("用户名已存在")
raise CustomError("请先登录")
@app.route("/login") 
def login(): 
username = "xxx" 
# 直接抛错！不用 return，不用写 jsonify 
if not username: raise CustomError("用户名不能为空") 
if username == "exist": 
raise CustomError("用户名已存在") 
return jsonify({"code": 200, "msg": "登录成功"})
抛出去 → 全局捕获 → 返回 JSON
超级方便！！！

4. 三者的区别（超级清晰）
异常	捕获场景	返回示例
404	接口地址不存在	接口不存在
500	代码崩溃、服务器错误	服务器内部错误
CustomError	你主动抛的业务错误	用户名不能为空

5. 为什么要用全局异常？（企业级理由）
1. 统一格式
所有错误长一样：
json
{
  "code": 400,
  "msg": "错误信息"
}
前端只需要写一套处理逻辑。
2. 代码更干净
不用到处写：
python
return jsonify(code=400, msg="xxx")
直接：
python
raise CustomError("xxx")
3. 安全
不暴露代码结构、不暴露报错详情。
4. 健壮
不会因为一个小错误导致整个接口崩溃。

6. 完整 全局异常代码
python
from flask import jsonify

# --------------------------
# 全局异常处理（必学必用）
# --------------------------

# 1. 捕获404 → 接口不存在
@app.errorhandler(404)
def handle_404(e):
    return jsonify(code=404, msg="接口不存在"), 404

# 2. 捕获500 → 服务器崩溃
@app.errorhandler(500)
def handle_500(e):
    return jsonify(code=500, msg="服务器内部错误"), 500

# 3. 自定义业务异常（最常用）
class CustomError(Exception):
    pass

@app.errorhandler(CustomError)
def handle_custom_error(e):
    return jsonify(code=400, msg=str(e)), 400

7. 你的登录 / 注册怎么用？（实战演示）
python
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    
    # 直接抛异常，自动捕获
    if not data:
        raise CustomError("请求格式错误")
        
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        raise CustomError("用户名或密码不能为空")
自动返回：
json
{ "code": 400, "msg": "用户名或密码不能为空" }

8. 最核心 4 句总结
1.404 捕获不存在的接口
2.500 捕获代码崩溃
3.CustomError 捕获业务错误
4.统一返回 JSON，前端好处理，接口更健壮


4. 分页与搜索接口
分页（结合 SQLAlchemy 分页器）
python
@app.route('/users', methods=['GET'])
def get_users():
    # 1. 获取前端传的分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # 2. SQLAlchemy 分页查询核心
    pagination = User.query.paginate(page=page, per_page=per_page, error_out=False)
    
    # 3. 组装标准分页返回格式
    result = {
        "total": pagination.total,        # 总记录数
        "pages": pagination.pages,        # 总页数
        "current_page": page,              # 当前页码
        "per_page": per_page,              # 每页条数
        "items": [{"id": u.id, "name": u.name} for u in pagination.items]
    }
    return jsonify(code=200, data=result)

详细知识点讲解
获取分页参数（前端传参）
python
page = request.args.get('page', 1, type=int)
per_page = request.args.get('per_page', 10, type=int)
知识点：
•request.args：获取 GET 请求 URL 后面的查询参数
例如：/users?page=2&per_page=5
•.get(key, default, type)
￮key：参数名
￮default：没传参数时的默认值
￮type：强制转换类型（这里必须 int，防止传字符串报错）
•page：当前第几页（默认第 1 页）
•per_page：每页显示多少条（默认 10 条）

 核心：SQLAlchemy paginate() 分页器
python
pagination = User.query.paginate(page=page, per_page=per_page, error_out=False)
这是 SQLAlchemy 官方自带分页，最安全、最标准，不用手写 limit/offset。
三个参数详解：
1.page=page
当前要查询的页码
2.per_page=per_page
每页多少条数据
3.error_out=False（非常重要）
￮True：页码超出范围 → 直接报 404 错误
￮False：页码超出 → 返回空列表，不报错（项目里必须用 False）

pagination 对象的所有属性
paginate() 返回的不是列表，是一个分页对象，包含所有分页信息：
属性	含义
pagination.items	当前页的数据列表（你要返回给前端的数据）
pagination.total	总记录数（符合条件的一共有多少条）
pagination.pages	总页数（自动计算：total /per_page）
pagination.page	当前页码
pagination.per_page	每页条数
pagination.has_prev	是否有上一页
pagination.has_next	是否有下一页
pagination.prev_num	上一页页码
pagination.next_num	下一页页码

列表推导式序列化
python
[{"id": u.id, "name": u.name} for u in pagination.items]
知识点：
•ORM 查询出来的是 模型对象（User 对象），不能直接返回给前端
•必须转成 字典（dict）
•用列表推导式批量转换，最简洁高效

标准分页返回结构
这个结构是 后端最标准的分页格式，前端直接就能用：
json
{
  "code": 200,
  "data": {
    "total": 100,      // 总条数
    "pages": 10,       // 总页数
    "current_page": 1, // 当前页
    "per_page": 10,    // 每页条数
    "items": []        // 当前页数据
  }
}

底层原理
paginate() 内部自动帮你执行两条 SQL：
1.查询总数
sql
SELECT COUNT(*) FROM user
2.查询当前页数据
sql
SELECT * FROM user LIMIT 10 OFFSET 0
你完全不用手写，SQLAlchemy 自动优化。

带条件查询的分页
例子：按状态查询 + 分页
python
User.query.filter_by(status=1).paginate(page=page, per_page=per_page, error_out=False)
分页前加过滤条件即可，用法完全一样。

常见坑（避坑指南）
1.不要自己用 limit + offset 分页
容易错、不规范、没有总数
2.一定要加 error_out=False
否则页号超了直接 404
3.必须转成字典再返回
模型对象不能 JSON 序列化
4.page 和 per_page 必须转 int
前端传字符串会报错

总结
这段代码就是 Flask + SQLAlchemy 最标准、最简洁、最通用的分页写法：接收前端页码 → 自动分页查询 → 返回标准分页结构。

总结
1.request.args 获取 GET 分页参数；
2.query.paginate() 是 SQLAlchemy 官方分页，自动算总数、总页数；
3.pagination 对象包含所有分页信息，items 是当前页数据；
4.必须把 ORM 对象转成字典才能返回 JSON；
5.error_out=False 保证页码越界不报错，只返回空列表。

搜索接口（模糊查询）
python
@app.route('/search', methods=['GET'])
def search_user():
    keyword = request.args.get('keyword', '')
    # 模糊查询（name包含keyword）
    users = User.query.filter(User.name.like(f"%{keyword}%")).all()
    return jsonify(code=200, data=[{"id": u.id, "name": u.name} for u in users])
四、进阶优化（提升接口健壮性与扩展性）
1. 蓝图（Blueprint）
项目模块化的核心，解决多接口、多模块代码混乱问题。
python
from flask import Blueprint
# 创建蓝图
user_bp = Blueprint('user', __name__, url_prefix='/user')  # 前缀/user
# 定义蓝图接口
@user_bp.route('/info')
def user_info():
    return "用户信息接口"
# 注册蓝图到app
app.register_blueprint(user_bp)

2. 跨域处理（CORS）
前后端分离项目需解决跨域问题，使用flask-cors。
•安装：pip install flask-cors
•使用：
python
from flask_cors import CORS
CORS(app, supports_credentials=True)  # 全局允许跨域
# 或指定蓝图/接口跨域
CORS(user_bp)
3. 配置管理
生产环境需分离配置，使用config.py+ 环境变量。
python
# config.py
class Config:
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:123456@localhost:3306/prod_db'
    JWT_SECRET_KEY = 'prod-secret-key'
class DevConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:123456@localhost:3306/dev_db'
    JWT_SECRET_KEY = 'dev-secret-key'
# app.py
app.config.from_object(DevConfig)  # 加载开发配置
五、部署上线（对应必学 8 点）
1. 开发环境与生产环境区分
•开发环境：app.run(debug=True)（内置服务器，仅用于测试）。
•生产环境：禁用debug，使用WSGI 服务器（Gunicorn）+ 反向代理（Nginx）。
2. 生产部署核心步骤
1.安装 Gunicorn：pip install gunicorn
2.启动 Gunicorn：gunicorn -w 4 -b 0.0.0.0:5000 app:app（-w 工作进程数，-b 绑定地址）
3.Nginx 反向代理：配置 Nginx 转发请求到 Gunicorn，处理静态文件、负载均衡。
nginx
server {
    listen 80;
    server_name your_domain.com;
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
4.服务器部署：将代码部署到云服务器（阿里云 / 腾讯云），配置防火墙开放端口，使用supervisor管理 Gunicorn 进程。
Flask + Redis 异步任务队列（耗时任务解耦）知识点整理
一、整体架构与核心思路
1. 架构图拆解（对应第一张图）
这个架构是Flask 异步任务处理的经典实现，核心目标是解决 Flask 同步接口无法处理耗时任务的问题，避免接口超时、服务阻塞。
模块	作用
调用者	发起任务请求（如前端 / 其他服务）
Flask API	接收请求，快速将任务写入任务队列，立即返回任务 ID，不执行耗时逻辑
任务队列（Redis List）	存储待执行的任务，用 lpush/brpop 实现生产者 - 消费者模型
Worker 进程	独立于 Flask 服务，持续从队列取任务、执行耗时操作，不占用 Flask 线程
结果存储（Redis Hash）	用 spider_result_dict 存储任务执行结果，通过任务 ID（tid）查询
结果队列（可选）	可用于结果回调，本方案用 Hash 存储结果，API 轮询查询结果
2. 为什么要这么写？（核心痛点解决）
•Flask 同步接口的局限：Flask 是同步 WSGI 服务，单线程 / 多线程模式下，若接口执行耗时操作（如爬虫、加密、计算），会阻塞后续请求，甚至超时。
•解耦请求与执行：把「接收请求」和「执行耗时任务」拆成两个独立环节，Flask 只做「任务入队」，毫秒级响应；Worker 异步执行任务，互不影响。
•高可用与可扩展：可启动多个 Worker 并行处理任务，支持任务重试、队列削峰，适合爬虫、批量处理等耗时场景。
•结果可查询：用 Redis Hash 存储结果，API 可通过任务 ID 轮询查询，实现异步任务的「提交 - 查询」流程。

二、核心代码模块拆解
1. Worker 核心逻辑（worker.py）
Worker 是独立运行的后台进程，负责「取任务→执行任务→存结果」，是耗时操作的实际执行者。
（1）get_task()：从 Redis 任务队列取任务
python
def get_task():
    REDIS_CONN_PARAMS = {
        "host": '127.0.0.1',
        "password": 'qwe123',
        "port": 6379,
        "encoding": 'utf-8'
    }
    conn = redis.Redis(**REDIS_CONN_PARAMS)
    # brpop：阻塞式弹出，队列空时等待timeout秒，无任务则返回None
    data = conn.brpop("spider_task_list", timeout=10)
    if not data:
        return
    # data[1]是队列中的任务数据，decode解码后json反序列化为字典
    return json.loads(data[1].decode('utf-8'))
知识点：
•brpop：Redis List 的阻塞式右弹出命令，区别于 rpop（非阻塞，空队列立即返回），brpop 会阻塞等待任务，避免 Worker 空转浪费 CPU。
•任务格式：队列中存储的是 JSON 字符串，包含 tid（任务唯一 ID）和 data（任务参数），反序列化后供 Worker 使用。
•编码处理：Redis 存储字节流，需 decode('utf-8') 转为字符串，再用 json.loads 转字典。
（2）set_result()：将任务结果写入 Redis Hash
python
def set_result(tid, value):
    REDIS_CONN_PARAMS = {
        "host": '127.0.0.1',
        "password": 'qwe123',
        "port": 6379,
        "encoding": 'utf-8'
    }
    conn = redis.Redis(**REDIS_CONN_PARAMS)
    # hset：向hash中写入键值对，key为tid，value为任务结果
    conn.hset("spider_result_dict", tid, value)
知识点：
•Redis Hash 结构：spider_result_dict 是一个 Hash 表，适合存储「任务 ID→结果」的键值对，支持快速查询（hget）、批量查询（hgetall）。
•为什么不用 List 存结果？List 是有序队列，无法通过任务 ID 快速定位结果，Hash 更适合结果存储与查询。
（3）run()：Worker 主循环
python
def run():
    while True:
        # 1.获取任务
        task_dict = get_task()
        if not task_dict:
            continue
        # 2.执行耗时操作（示例：MD5加密）
        ordered_string = task_dict['data']
        encrypt_string = ordered_string + "560c52ccd288fed045859ed18bffd973"
        obj = hashlib.md5(encrypt_string.encode('utf-8'))
        sign = obj.hexdigest()
        # 3.写入结果到Redis Hash
        tid = task_dict['tid']
        set_result(tid, sign)

if __name__ == '__main__':
    run()
知识点：
•while True 死循环：Worker 持续运行，不断从队列取任务，实现「常驻后台处理任务」。
•耗时操作示例：本案例用 MD5 加密模拟耗时任务，实际场景可替换为爬虫、数据计算、文件处理等。
•任务解耦：Worker 与 Flask 完全独立，启动后不依赖 Flask 服务，可单独部署、多实例并行。

2. Flask API 核心逻辑（补充完整）
Flask 作为「任务生产者」，只负责接收请求、生成任务 ID、任务入队，不执行耗时操作。
python
from flask import Flask, request, jsonify
import redis
import uuid
import json

app = Flask(__name__)
# Redis连接配置（与Worker一致）
REDIS_CONN_PARAMS = {
    "host": '127.0.0.1',
    "password": 'qwe123',
    "port": 6379,
    "decode_responses": True  # 自动解码，无需手动decode
}
conn = redis.Redis(**REDIS_CONN_PARAMS)

# 1. 提交任务接口（耗时任务入口）
@app.route("/submit_task", methods=["POST"])
def submit_task():
    # 接收任务参数
    data = request.json.get("data")
    if not data:
        return jsonify({"code": 400, "msg": "参数错误"})
    
    # 生成唯一任务ID（tid）
    tid = str(uuid.uuid4())
    # 构造任务字典，序列化为JSON字符串
    task_dict = {"tid": tid, "data": data}
    task_json = json.dumps(task_dict)
    
    # 任务入队（左推到spider_task_list）
    conn.lpush("spider_task_list", task_json)
    
    # 立即返回任务ID，不等待任务执行
    return jsonify({"code": 200, "msg": "任务提交成功", "tid": tid})

# 2. 查询任务结果接口
@app.route("/get_result/<tid>", methods=["GET"])
def get_result(tid):
    # 从Redis Hash中查询结果
    result = conn.hget("spider_result_dict", tid)
    if not result:
        return jsonify({"code": 202, "msg": "任务执行中，请稍后查询"})
    return jsonify({"code": 200, "msg": "查询成功", "tid": tid, "result": result})

if __name__ == '__main__':
    app.run(debug=True)
知识点：
•任务 ID 生成：用 uuid.uuid4() 生成全局唯一的任务 ID，确保结果查询的唯一性。
•lpush 入队：Flask 作为生产者，用 lpush 向 spider_task_list 左推任务，Worker 用 brpop 右弹，实现「先进先出」队列。
•接口解耦：submit_task 接口毫秒级响应，不阻塞；get_result 接口供调用者轮询查询结果，实现异步交互。
•decode_responses=True：Redis 客户端自动将字节流解码为字符串，简化代码，无需手动 decode。

三、核心技术知识点汇总
1. Redis 相关知识点
•Redis List 实现任务队列：
•命令：lpush（生产者入队）、brpop（消费者阻塞式出队）
•优势：原子性、高性能、支持阻塞等待，适合生产者 - 消费者模型
•Redis Hash 实现结果存储：
2.命令：hset（写入结果）、hget（查询结果）、hgetall（批量查询）
3.优势：O (1) 查询效率，适合键值对存储，支持过期时间（可给任务结果设置过期，自动清理）
4.Redis 连接配置：
5.关键参数：host/port/password/encoding/decode_responses
￮注意：Flask 与 Worker 必须使用相同的 Redis 连接配置，确保读写同一个队列 / 结果表
2. Flask 异步任务解耦知识点
•同步 vs 异步：
￮同步：Flask 接口直接执行耗时任务，阻塞请求，并发能力差
￮异步：Flask 只做任务入队，Worker 异步执行，并发能力强，支持高可用
•适用场景：
￮耗时操作：爬虫、数据计算、文件处理、短信 / 邮件发送、批量导入等
￮高并发场景：避免接口超时，提升服务稳定性
•架构优势：
￮解耦：请求与执行分离，Flask 专注于接口服务，Worker 专注于任务处理
￮可扩展：可启动多个 Worker 并行处理，支持分布式部署
￮削峰：队列缓冲瞬时高并发任务，避免服务崩溃
3. 代码优化与生产环境注意事项
•连接池优化：避免每次操作都创建 Redis 连接，使用 redis.ConnectionPool 复用连接，提升性能
python
pool = redis.ConnectionPool(**REDIS_CONN_PARAMS)
conn = redis.Redis(connection_pool=pool)
•异常处理：Worker 中添加 try-except 捕获任务执行异常，避免 Worker 崩溃，支持任务重试
•任务持久化：Redis 持久化配置（RDB/AOF），避免服务重启导致任务丢失
•Worker 守护进程：用 supervisor/systemd 管理 Worker 进程，确保后台常驻、崩溃自动重启
•结果过期清理：给 Redis Hash 中的结果设置过期时间（expire），自动清理历史任务，避免内存占用
•并发控制：根据服务器性能调整 Worker 数量，避免过多 Worker 占用资源

四、完整流程梳理（从请求到结果）
1.调用者：向 Flask 的 /submit_task 接口发送任务参数
2.Flask API：
￮接收参数，生成唯一 tid
￮构造任务字典，序列化为 JSON
￮lpush 写入 spider_task_list 队列
￮立即返回 tid 给调用者
3.Worker 进程：
￮brpop 阻塞从队列取任务，无任务时等待
￮反序列化任务数据，执行耗时操作（如 MD5 加密）
￮hset 将结果写入 spider_result_dict Hash，key 为 tid
4.调用者：轮询 /get_result/<tid> 接口查询结果
5.Flask API：从 Redis Hash 中 hget 结果，返回给调用者

五、常见问题与排错
1.Worker 取不到任务：
￮检查 Redis 服务是否启动、连接配置（host/port/password）是否一致
￮检查队列名称是否一致（spider_task_list）
￮检查任务是否成功入队（用 redis-cli llen spider_task_list 查看队列长度）
2.结果查询不到：
￮检查 Worker 是否正常执行任务、是否写入结果
￮检查 tid 是否正确，是否存在拼写错误
￮检查 Redis Hash 中是否有数据（redis-cli hgetall spider_result_dict）
3.Flask 接口报错：
￮检查 Redis 连接是否正常，是否安装 redis-py 库
￮检查 JSON 序列化 / 反序列化是否正确，避免格式错误
4.Worker 崩溃：
￮检查任务执行是否有异常，添加 try-except 捕获
￮检查 Redis 连接是否断开，添加重连机制




