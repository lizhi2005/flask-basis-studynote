from flask import Flask, request, jsonify
import redis
import uuid
import json

app = Flask(__name__)

# Redis连接配置（与Worker一致）
REDIS_CONN_PARAMS = {
    "host": '127.0.0.1',
    "port": 6379,
    "decode_responses": True  # 自动解码，无需手动decode
}
pool = redis.ConnectionPool(**REDIS_CONN_PARAMS)
conn = redis.Redis(connection_pool=pool)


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









