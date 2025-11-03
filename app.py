from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('quiz.html')

@app.route('/submit', methods=['POST'])
def submit():
    score = 0
    answers = {
        "q1": "red",
        "q2": "pen",
        "q3": "photosynthesis",
        "q4": "engine",
        "q5": "to breathe"
    }

    for key in answers:
        user_answer = request.form.get(key, "").lower().strip()
        if user_answer == answers[key]:
            score += 1

    return f"<h1>You got {score} out of {len(answers)} correct!</h1>"

if __name__ == '__main__':
    app.run(debug=True)
