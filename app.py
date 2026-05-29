from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():

    task = request.form['task']

    priority = "Medium"

    if "exam" in task.lower():
        priority = "High"

    elif "assignment" in task.lower():
        priority = "High"

    elif "practice" in task.lower():
        priority = "Low"

    tasks.append({
        'task': task,
        'priority': priority
    })

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)