import redis

REDIS_CONN_PARAMS = {
    "host": "localhost",
    "port": 6379,
    "encoding": "utf-8",
    "decode_responses": True  # 自动将字节解码为字符串
}
conn=redis.Redis(**REDIS_CONN_PARAMS)
conn.lpush("test_spider_task_list","123")
conn.lpush("test_spider_task_list","456")
data=conn.rpop("test_spider_task_list")
print(data)
。