






import os

from werkzeug.utils import secure_filename
import ollama
import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, session




app = Flask(__name__)
app.secret_key = "une_clé_ultra_secrète"
app.config['UPLOAD_FOLDER'] = 'static/uploads'
 
@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['file']
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        session['filepath']=os.path.join(app.config['UPLOAD_FOLDER'], filename)

        return redirect(url_for('display_file', name=file.filename))
    return render_template('upload.html')
 
@app.route('/story/<name>')
def display_file(name):
    path = session['filepath']
    with open(path, 'rb') as file:
        response = ollama.chat(
            model='gemma3:latest',
            messages=[
            {
                'role': 'user',
                'content': "Ecrits une histoire drole en te basant sur l'image",
                'images': [file.read()],
            },
            ],
        )
    content=response['message']['content']
    return render_template('story.html',response=content)

 

            

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
            
            
