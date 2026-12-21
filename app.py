from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
	return "Akshat Garg 260840128008 is running actions"

if __name__=="__main__":
	app.run("0.0.0.0",port=8100)
