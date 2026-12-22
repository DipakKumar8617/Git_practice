from flask import Flask, request, render_template
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    x = datetime.datetime.now()
    current_time = x.strftime("%c")

    print(current_time)

    return render_template('index.html', time=current_time)

@app.route('/submit')
def submit():
    name=request.args.get('name')
    return f"Hello, {name}!"

##@app.route('/api/<name>')
##def name(name):
##    lenth=len(name)
 ##   if lenth > 5:
 ##       return "Name is too long"
  ##  else:
   ##     return "Nice Name!"

@app.route('/api')
def name():
    name=request.values.get('name')
    age=request.values.get('age')
    result= { 
        "name": name,
        "age": age,
    }
    return result
    

if __name__ == '__main__':
    app.run(debug=True)       #Debug on help any changes reflect in real time without restarting the server


