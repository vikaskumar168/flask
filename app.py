from flask import Flask


app = Flask(__name__)

# Url routing
@app.route("/", methods=["GET"])
def home():
    return "<h1>Welcome to home page!</h1>"

#this is how passing parameters in url works. by default it is string
@app.route("/success/<score>")
def success(score):
    return "Person has passed the test and his/her score is: " + score


#when we want to validate parameter type we can specify it in the route
@app.route("/fail/<int:score>")
def fail(score):
    return "Person has failed the test and his/her score is: " + str(score)

if __name__ == "__main__":
    app.run(debug=True)