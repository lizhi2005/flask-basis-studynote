from flask import Flask,request,jsonify
import hashlib
import pymysql,dbutils


app = Flask(__name__)
@app.route('/')
def index():
    return "Hello Flask!"



# 定义一个通用的数据库查询函数
# 功能：执行 SQL 查询，返回 **单条结果** (一行数据)
# 参数：
#   sql：要执行的 SQL 语句
#   para：SQL 语句中的参数（防止 SQL 注入）
def fetchone(sql, para):

    # 1. 创建数据库连接
    # host：数据库地址（本地就是 localhost）
    # user：数据库用户名（默认 root）
    # passwd：数据库密码
    # charset：字符集，必须是 utf8
    # db：要连接的数据库名（你这里是 bili）
    conn = pymysql.connect(
        host="localhost",
        user="root",
        passwd="lizhi20050914",
        charset="utf8",
        db="bili"
    )

    # 2. 创建游标（相当于操作数据库的“手”）
    # 所有 SQL 语句都要通过游标执行
    cursor = conn.cursor()

    # 3. 执行 SQL 语句
    # sql：你传进来的查询语句
    # para：参数（比如 token）
    cursor.execute(sql, para)

    # 4. 获取查询结果 **只拿一条数据**
    # 比如根据 token 查用户，只会返回一行
    # 如果没找到，返回 None
    result = cursor.fetchone()

    # 5. 关闭游标（用完关掉，释放资源）
    cursor.close()

    # 6. 关闭数据库连接（非常重要！）
    conn.close()

    # 7. 把查询到的结果返回给调用者
    return result



@app.route("/bili",methods=["POST"])
def bili():
    token = request.json.get("token")
    if not token:
        return jsonify({"status":False,"error":"认证失败"})

    result=fetchone('select * from user where token=%s',[token,])


    if not result:
        return jsonify({"status": False, "error": "认证失败"})
    ordered_string=request.json.get("ordered_string")
    if not ordered_string:
        return jsonify({"status":False,"error":"参数错误"})

    encrypted_string=ordered_string+"5206d97a-8d91-403d-bfe1-9ae45d21efa4"
    obj=hashlib.md5(encrypted_string.encode('utf-8'))
    sign=obj.hexdigest()
    return jsonify({"status":True,"data":sign})


if __name__=="__main__":
    app.run(debug=True)
