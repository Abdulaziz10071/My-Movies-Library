from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import requests



'''
Red underlines? Install the required packages first:
Open the Terminal in PyCharm (bottom left).

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)

##CREATE DATABASE
class Base(DeclarativeBase):
    pass

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///new-movies-collection.db"

# Create the extension
db = SQLAlchemy(model_class=Base)
# Initialise the app with the extension
db.init_app(app)


##CREATE TABLE, or define the existing one..
class Movie(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str] = mapped_column(String(250), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)
    ranking: Mapped[float] = mapped_column(Float, nullable=False)
    review: Mapped[str] = mapped_column(String(250), nullable=True)
    img_url: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)


class EditForm(FlaskForm):
    rating = StringField(label='Your Rating Out of 10 e.g. 7.5')
    review = StringField(label='Your Review')
    submit = SubmitField(label='Done')

class AddForm(FlaskForm):
    movie_title = StringField(label='Movie Title')
    submit = SubmitField(label='Add Movie')



@app.route("/")
def home():
    # Movies list
    with app.app_context():
        # Retrieve movies ordered by rating to assign rankings
        movies = Movie.query.order_by(Movie.rating.desc()).all()

        # Assign rankings based on sorted order
        for index, movie in enumerate(movies, start=1):
            movie.ranking = index

        # Commit the changes to the database
        db.session.commit()

        # Retrieve movies ordered by ranking in descending order
        all_movies = Movie.query.order_by(Movie.ranking.desc()).all()

    return render_template("index.html", movies=all_movies)

@app.route('/edit/<int:movie_id>', methods=["GET", "POST"])
def edit(movie_id):
    form = EditForm()
    movie = Movie.query.get_or_404(movie_id)

    if form.validate_on_submit():  # Validates the form data

        # Check if the rating field is empty
        if form.rating.data:
            movie.rating = float(form.rating.data)  # Update if not empty
        # Check if the review field is empty
        if form.review.data:
            movie.review = form.review.data  # Update if not empty
        db.session.commit()

        return redirect(url_for('home'))

    else:

        return render_template('edit.html', movie=movie, form=form)


@app.route('/delete/<int:movie_id>')
def delete(movie_id):
    # DELETE A RECORD BY ID
    movie_to_delete = db.get_or_404(Movie, movie_id)
    # Alternative way to select the movie to delete.
    # movie_to_delete = db.session.execute(db.select(Movie).where(Movie.id == movie_id)).scalar()
    db.session.delete(movie_to_delete)
    db.session.commit()
    return redirect(url_for('home'))

@app.route('/add', methods=["GET", "POST"])
def add():
    add_form = AddForm()
    if add_form.validate_on_submit():
        if add_form.movie_title.data:

            API_KEY = '0b504dae79a024d4b2efc5bd6803e46a'

            movie_title = add_form.movie_title.data.title()
            url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_title}"

            movies = requests.get(url).json()['results']
            # movies_titles = [movie['original_title'] for movie in movies]
            # release_dates = [movie['release_date'] for movie in movies]
            if movies:
                return render_template('select.html', movies=movies)
    return render_template('add.html', form=add_form)

@app.route('/select/<movie_title>')
def select(movie_title):
    API_KEY = '0b504dae79a024d4b2efc5bd6803e46a'

    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_title}"

    movies = requests.get(url).json()['results']
    for movie in movies:
        if movie['original_title'] == movie_title:
            title = movie['original_title']
            description = movie['overview']
            base_img_url = 'https://image.tmdb.org/t/p/original'
            img_url = f"{base_img_url}{movie['poster_path']}"
            year = int(movie['release_date'].split("-")[0])
            with app.app_context():
                new_movie = Movie(
                    title=title,
                    year=year,
                    description=description,
                    rating=0,
                    ranking=0,
                    review=None,
                    img_url=img_url
                )

                db.session.add(new_movie)
                db.session.commit()

                return redirect(url_for('edit', movie_id=new_movie.id))



    return "<h2>Couldn't Find The Requested Movie!</h2>"



if __name__ == '__main__':
    app.run(debug=True)
