from flask import Flask, request, render_template, make_response

app = Flask(__name__)

@app.route('/')
@app.route('/')
def index():
    user_language = request.cookies.get('user_language')
    return render_template('index.html', user_language=user_language)


@app.route('/set_language/<language>')
def set_language(language):
    response = make_response(render_template('set_language.html'))
    response.set_cookie('user_language', language, max_age=60*60*24)
    return response

if __name__ == '__main__':
    app.run(debug=False)