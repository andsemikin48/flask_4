from flask import Flask, render_template, request, redirect, url_for
from models import db, Notes
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/notes', methods=['GET', 'POST'])
def diary():
    if request.method == 'POST':
        title = request.form.get('title')
        subtitle = request.form.get('subtitle')
        text = request.form.get('text')

        if title and text:
            new_note = Notes(title=title, subtitle=subtitle, text=text)
            db.session.add(new_note)
            db.session.commit()

        return redirect(url_for('diary'))

    notes = Notes.query.order_by(Notes.id.desc()).all()
    return render_template('notes.html', notes=notes)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)