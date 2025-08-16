from flask import Flask
app=Flask(__name__)
@app.route('/')
def hel():
    return "just fromflask website python"
if __name__== "__main__":
    app.run(host='0.0.0.0', port=5050)

