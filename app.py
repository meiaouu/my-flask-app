from flask import Flask, render_template
app = Flask(__name__)

@app.route('/') 
def home():
    hobbies = ["Drawing", "Gym", "Gaming", "Coding"]
    software = ["static/images/sublime.png", "static/images/vscode.png", "static/images/microsoft.png", "static/images/netbeans.png"]
    return render_template('home.html', hobbies=hobbies, software=software)
@app.route('/projects')
def projects():
    return render_template('projects.html')



app.run(debug=True)