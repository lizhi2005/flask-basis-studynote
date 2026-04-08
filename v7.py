import pymysql
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity

app = Flask(__name__)

# JWT 配置
app.config['JWT_SECRET_KEY'] = 'your-secret-key-123456'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 3600
jwt = JWTManager(app)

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

def connect_db(sql, para=None, is_query=True):
    conn = None
    cursor = None
    try:
        conn = pymysql.connect(
            host='localhost',
            user="root",
            password="lizhi20050914",
            database="bili",
            charset="utf8",
        )
        cursor = conn.cursor()
        cursor.execute(sql, para or ())

        # 区分查询和写操作
        if is_query:
            result = cursor.fetchall()
            return result
        else:
            conn.commit()  # ✅ 写操作必须提交事务！
            return True  # 写操作返回成功标识
    except Exception as e:
        if conn:
            conn.rollback()  # ❌ 出错时回滚事务
        print(f"数据库错误: {e}")  # 打印错误日志，方便排查
        raise  # ✅ 把异常抛给外层，让try-except能捕获到
    finally:
        # ✅ 无论成功失败，都关闭连接，避免资源泄漏
        if cursor:
            cursor.close()
        if conn:
            conn.close()
@app.route("/")
def hello_world():
    return "Hello World!"
# =====================注册接口 =====================
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()  # ✅ 更安全的JSON获取方式
    if not data:
        return jsonify(msg="请求体不是合法JSON", code=400), 400

    username = data.get('username')
    password = data.get('password')

    if not username:
        raise CustomError("用户名不能为空")  # 👈 就是你截图的用法！

    if username == "exist":
        raise CustomError("用户名已存在")
    # 密码加密
    hashed_pwd = generate_password_hash(password)

    try:
        # 写操作，is_query设为False
        connect_db(
            "INSERT INTO users (username, password) VALUES (%s, %s)",
            (username, hashed_pwd),
            is_query=False
        )
        return jsonify(msg="注册成功", code=200), 200
    except pymysql.err.IntegrityError:
        # 精准捕获用户名重复的异常
        return jsonify(msg="用户名已存在", code=400), 400
    except Exception as e:
        return jsonify(msg=f"注册失败: {str(e)}", code=500), 500


# ===================== 登录接口 =====================
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data:
        return jsonify(msg="请求体不是合法JSON", code=400), 400

    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify(msg="请输入用户名和密码", code=400), 400

    try:
        # 查询操作，is_query默认True
        user = connect_db("SELECT password FROM users WHERE username = %s", (username,))
    except Exception as e:
        return jsonify(msg=f"查询失败: {str(e)}", code=500), 500

    if user and len(user) > 0:
        db_password = user[0][0]
        if check_password_hash(db_password, password):
            token = create_access_token(identity=username)
            return jsonify(access_token=token, code=200), 200

    return jsonify(msg="账号或密码错误", code=401), 401


# ===================== 受保护接口 =====================
@app.route('/protected', methods=['GET'])
@jwt_required()
def protected():
    current_user = get_jwt_identity()
    return jsonify(logged_in_as=current_user, msg="访问成功", code=200), 200


if __name__ == '__main__':
    # ✅ 显式指定端口，避免冲突
    app.run(host='127.0.0.1', port=5000, debug=True)