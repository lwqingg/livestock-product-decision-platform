# from flask import Flask, render_template, request
# import requests
#
# app = Flask(__name__)
# history_lst=[]
# @app.route('/', methods=['GET', 'POST'])
# def index():
#     if request.method == 'POST':
#         user_question = request.form.get('question')
#         if user_question:
#             response = requests.post('http://localhost:6006', json={'prompt': user_question,'history':history_lst})
#             answer = response.json().get('response', 'No response received')
#             print(response)
#             history_lst.append(response.json().get('history','No response received'))
#             return render_template('index.html', question=user_question, answer=answer)
#     return render_template('index.html', question=None, answer=None)
#
# if __name__ == '__main__':
#     app.run(debug=True)
from flask import Flask, render_template, request
import requests

app = Flask(__name__)
history_lst = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_question = request.form['question']
        if user_question:
            response = requests.post('http://localhost:6006', json={'prompt': user_question, 'history': history_lst})
            answer = response.json().get('response', 'No response received')
            print(response.json())
            history_lst.append(response.json().get('history', 'No response received'))
            return render_template('index.html', question=user_question, answer=answer)
    return render_template('index.html', question=None, answer=None)

if __name__ == '__main__':
    app.run(debug=True)