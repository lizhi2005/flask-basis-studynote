import pymysql
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity

# 初始化 Flask 应用
app = Flask(__name__)

# ===================== JWT 配置 =====================
# JWT 密钥（生产环境请替换为复杂的环境变量密钥，切勿硬编码！）
app.config['JWT_SECRET_KEY'] = 'your-secret-key-123456'
# 访问令牌有效期（单位：秒，这里设置为1小时）
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 3600
# 初始化 JWT 管理器
jwt = JWTManager(app)

# ===================== 全局异常处理（核心知识点） =====================
# 1. 捕获 404 错误：接口不存在
@app.errorhandler(404)
def handle_404(e):
    return jsonify(code=404, msg="接口不存在"), 404

# 2. 捕获 500 错误：服务器内部错误
@app.errorhandler(500)
def handle_500(e):
    return jsonify(code=500, msg="服务器内部错误"), 500

# 3. 自定义业务异常类：用于业务逻辑中直接抛错，统一返回格式
class CustomError(Exception):
    pass

# 捕获自定义业务异常，统一返回 400 错误
@app.errorhandler(CustomError)
def handle_custom_error(e):
    return jsonify(code=400, msg=str(e)), 400

# ===================== 数据库工具函数（pymysql 封装） =====================
def connect_db(sql, para=None, is_query=True):
    """
    通用数据库操作封装
    :param sql: 要执行的 SQL 语句
    :param para: SQL 参数（元组形式，防SQL注入）
    :param is_query: 是否为查询操作，True 为查询，False 为增删改
    :return: 查询返回结果，写操作返回 True，异常抛出
    """
    conn = None
    cursor = None
    try:
        # 建立数据库连接
        conn = pymysql.connect(
            host='localhost',
            user="root",
            password="lizhi20050914",
            database="bili",
            charset="utf8",
        )
        cursor = conn.cursor()
        # 执行 SQL（参数化查询，防SQL注入）
        cursor.execute(sql, para or ())

        # 区分查询和写操作
        if is_query:
            # 查询操作：返回所有结果
            result = cursor.fetchall()
            return result
        else:
            # 写操作：必须提交事务
            conn.commit()
            return True
    except Exception as e:
        # 出错时回滚事务，避免数据不一致
        if conn:
            conn.rollback()
        # 打印错误日志，方便排查问题
        print(f"数据库错误: {e}")
        # 把异常抛给外层，让上层可以捕获处理
        raise
    finally:
        # 无论成功失败，都关闭游标和连接，避免资源泄漏
        if cursor:
            cursor.close()
        if conn:
            conn.close()

# ===================== 基础测试接口 =====================
@app.route("/")
def hello_world():
    return "Hello World! Flask 基础学习项目"

# ===================== 用户注册接口 =====================
@app.route('/register', methods=['POST'])
def register():
    # 安全获取 JSON 请求体
    data = request.get_json()
    if not data:
        return jsonify(msg="请求体不是合法JSON", code=400), 400

    # 提取参数
    username = data.get('username')
    password = data.get('password')

    # 业务校验：直接抛自定义异常，由全局处理器统一返回
    if not username:
        raise CustomError("用户名不能为空")
    if not password:
        raise CustomError("密码不能为空")

    # 密码加密（使用 werkzeug 安全哈希，不可逆）
    hashed_pwd = generate_password_hash(password)
    try:
        # 执行插入操作（写操作，is_query=False）
        connect_db(
            "INSERT INTO users (username, password) VALUES (%s, %s)",
            (username, hashed_pwd),
            is_query=False
        )
        return jsonify(msg="注册成功", code=200), 200
    except pymysql.err.IntegrityError:
        # 精准捕获主键/唯一索引冲突，返回用户名已存在
        return jsonify(msg="用户名已存在", code=400), 400
    except Exception as e:
        return jsonify(msg=f"注册失败: {str(e)}", code=500), 500

# ===================== 用户登录接口 =====================
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data:
        return jsonify(msg="请求体不是合法JSON", code=400), 400

    username = data.get('username')
    password = data.get('password')

    # 参数校验
    if not username or not password:
        return jsonify(msg="请输入用户名和密码", code=400), 400

    try:
        # 查询用户密码（参数化查询，防SQL注入）
        user = connect_db("SELECT password FROM users WHERE username = %s", (username,))
    except Exception as e:
        return jsonify(msg=f"查询失败: {str(e)}", code=500), 500

    # 校验用户是否存在 + 密码是否正确
    if user and len(user) > 0:
        db_password = user[0][0]
        if check_password_hash(db_password, password):
            # 密码正确，生成 JWT 访问令牌
            token = create_access_token(identity=username)
            return jsonify(access_token=token, code=200), 200

    # 用户不存在或密码错误，统一返回 401
    return jsonify(msg="账号或密码错误", code=401), 401

# ===================== 受保护接口（JWT 认证） =====================
@app.route('/protected', methods=['GET'])
@jwt_required()  # 必须携带有效 JWT 令牌才能访问
def protected():
    # 获取当前登录用户身份
    current_user = get_jwt_identity()
    return jsonify(logged_in_as=current_user, msg="访问成功", code=200), 200

# ===================== 启动服务 =====================
if __name__ == '__main__':
    # 显式指定 host 和端口，debug 模式仅开发环境使用
    app.run(host='127.0.0.1', port=5000, debug=True)
