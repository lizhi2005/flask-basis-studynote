from flask import Flask,request,jsonify
import hashlib

app = Flask(__name__)
@app.route('/')
def index():
    return "Hello Flask!"




def get_user_dict():
    info_dict = {}
    with open('db.txt','r',encoding="utf-8") as f:
        for line in f:
            line=line.strip()
            token,name=line.split(',')
            info_dict[token]=name
    return info_dict


@app.route("/bili",methods=["POST"])
def bili():
    token = request.json.get("token")
    if not token:
        return jsonify({"status":False,"error":"认证失败"})

    user_dict=get_user_dict()
    if token not in user_dict:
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
















