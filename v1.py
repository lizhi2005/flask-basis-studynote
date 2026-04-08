from flask import Flask,jsonify

app=Flask(__name__)


#网站访url 就会  执行  index这个函数
@app.route("/cg",methods=["GET","POST"])
def index():
    return jsonify({"status":True,"data":"qwegudygbcf"})


@app.route("/sb")
def home():
    return "失败"
if __name__=="__main__":
    app.run(debug=True)
