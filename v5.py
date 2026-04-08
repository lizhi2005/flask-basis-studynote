from flask import Flask, request, jsonify
from dbutils.pooled_db import PooledDB  # 额外引入数据库连接池
import redis
import uuid,json
app = Flask(__name__)

# Redis连接配置（与Worker保持一致）
REDIS_CONN_PARAMS = {
    "host": '127.0.0.1',
    "port": 6379,
    "encoding": 'utf-8'
}

# 全局Redis连接（基于连接池）
pool = redis.ConnectionPool(**REDIS_CONN_PARAMS)
redis_conn = redis.Redis(connection_pool=pool)


@app.route("/task", methods=["POST"])
def task():
    """
    请求格式: {"ordered_string": "需要处理的内容"}
    返回: 任务ID + 正在处理提示
    """
    # 1. 获取参数
    ordered_string = request.json.get("ordered_string")
    if not ordered_string:
        return jsonify({"status": False, "error": "参数错误"})

    # 2. 生成唯一任务ID
    tid = str(uuid.uuid4())  # 生成UUID

    # 3. 构造任务字典并入队 (lpush)
    task_dict = {"tid": tid, "data": ordered_string}
    redis_conn.lpush("spider_task_list", json.dumps(task_dict))

    # 4. 立即返回 (不等待耗时操作)
    return jsonify({
        "status": True,
        "data": tid,
        "message": "正在处理中，预计1分钟完成"
    })


@app.route("/result", methods=["GET"])
def result():
    """
    请求格式: /result?tid=任务ID
    返回: 未完成/已完成 (完成后自动删除该任务结果)
    """
    # 1. 获取TID
    tid = request.args.get("tid")
    if not tid:
        return jsonify({"status": False, "error": "参数错误"})

    # 2. 从Redis Hash中查询结果
    sign = redis_conn.hget("spider_result_dict", tid)

    if not sign:
        # 结果不存在，任务仍在处理中
        return jsonify({"status": True, "data": "", "message": "未完成，请继续等待"})
    else:
        # 结果存在，读取后删除该键 (避免数据堆积)
        sign_string = sign.decode('utf-8')
        redis_conn.hdel("spider_result_dict", tid)
        return jsonify({"status": True, "data": sign_string})

    if __name__ == '__main__':
        # 绑定0.0.0.0允许外部访问，端口5000
        app.run(host="0.0.0.0", port=5000, debug=True)











