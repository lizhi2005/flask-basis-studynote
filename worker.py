import redis
import json  # 必须导入 json

# 1. 定义Redis连接参数
REDIS_CONN_PARAMS = {
    "host": '127.0.0.1',
    "port": 6379,
    "encoding": 'utf-8'
}


def get_task():

    # 2. 建立连接
    conn = redis.Redis(**REDIS_CONN_PARAMS)

    # 3. 阻塞弹出任务
    # 队列名: "spider_task_list", 超时10秒
    data = conn.brpop("spider_task_list", timeout=10)

    # 4. 处理返回值 & 反序列化
    if not data:
        return None  # 超时无任务返回None

    # data[0]是队列名, data[1]才是具体的任务JSON字符串
    # 解码bytes -> str -> 转JSON字典
    return json.loads(data[1].decode('utf-8'))


def set_result(tid, value):
    # 2. 建立连接
    conn = redis.Redis(**REDIS_CONN_PARAMS)

    # 3. 写入Hash表
    # Key: "spider_result_dict", Field: tid(任务ID), Value: 计算结果
    conn.hset("spider_result_dict", tid, value)


def run():
    while True:
        # 1. 获取任务
        task_dict = get_task()

        # 2. 如果无任务，跳过本次循环，继续等待
        if not task_dict:
            continue

        # 3. 执行耗时操作 (示例：MD5加密)
        # 假设 task_dict 结构: {"tid": "xxx", "data": "原始字符串"}
        ordered_string = task_dict['data']
        # 拼接固定密钥 (课上示例的密钥)
        encrypt_string = ordered_string + "560c52ccd288fed045859ed18bffd973"

        # 计算MD5签名
        import hashlib  # 需导入 hashlib
        obj = hashlib.md5(encrypt_string.encode('utf-8'))
        sign = obj.hexdigest()

        # 4. 写入结果
        tid = task_dict['tid']
        set_result(tid, sign)


if __name__ == '__main__':
    run()















