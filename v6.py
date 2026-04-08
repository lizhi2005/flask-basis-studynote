import pymysql
from flask import Flask, render_template, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity

app=Flask(__name__)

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

#只执行查询
def connect_db(sql,para):
    conn = pymysql.connect(
        host='localhost',
        user="root",
        password="lizhi20050914",
        database="bili",
        charset="utf8",
    )

    cursor=conn.cursor()
    cursor.execute(sql,para)
    result=cursor.fetchall()
    print(result)
    cursor.close()
    conn.close()
    return result



@app.route("/flask_test",methods=['GET','POST'])
def flask_test():
    user=request.args.get('user')
    password=request.args.get('password')
    print(user,password)
    return f"hello,{user}"

if __name__ == '__main__':
    app.run(debug=True)


















