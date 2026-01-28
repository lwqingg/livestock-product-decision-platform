from flask import Flask, render_template, request
import requests

app = Flask(__name__)
history_lst=[]
@app.route('/', methods=['GET', 'POST'])
def index():
    response_data = None
    text = ""
    if request.method == 'POST':
        question = request.form['question']
        if question:
            api_url = "http://localhost:6006"
            response_data = requests.post(api_url, json={'prompt': question,'history':history_lst}).json()
            print(type(response_data))
            text = response_data.get("response")
    print(text)
    return render_template('chat.html', response=text)

if __name__ == '__main__':
    app.run(debug=True)