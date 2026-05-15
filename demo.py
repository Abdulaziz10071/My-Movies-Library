# from flask import Flask, render_template, redirect, url_for, request
# from flask_bootstrap import Bootstrap5
# from flask_sqlalchemy import SQLAlchemy
# from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
# from sqlalchemy import Integer, String, Float
# from flask_wtf import FlaskForm
# from wtforms import StringField, SubmitField
# from wtforms.validators import DataRequired
# import requests
#
#
# app = Flask(__name__)
#
# ##CREATE DATABASE
# class Base(DeclarativeBase):
#     pass
#
# app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///new-movies-collection.db"
#
# # Create the extension
# db = SQLAlchemy(model_class=Base)
# # Initialise the app with the extension
# db.init_app(app)
#
#
# ##CREATE TABLE, or define the existing one..
# class Movie(db.Model):
#     id: Mapped[int] = mapped_column(Integer, primary_key=True)
#     title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
#     year: Mapped[int] = mapped_column(Integer, nullable=False)
#     description: Mapped[str] = mapped_column(String(250), nullable=False)
#     rating: Mapped[float] = mapped_column(Float, nullable=False)
#     ranking: Mapped[int] = mapped_column(Integer, nullable=False)
#     review: Mapped[str] = mapped_column(String(250), nullable=True)
#     img_url: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
#
# # # Create table schema in the database. Requires application context.
# # # There is no need to run this line of code if the database already exists.
# # with app.app_context():
# #     db.create_all()
#
#
#
# # Add a movie
# with app.app_context():
#     new_movie = Movie(
#         title="Phone Booth",
#         year=2002,
#         description="Publicist Stuart Shepard finds himself trapped in a phone booth, pinned down by an extortionist's sniper rifle. Unable to leave or receive outside help, Stuart's negotiation with the caller leads to a jaw-dropping climax.",
#         rating=7.3,
#         ranking=10,
#         review="My favourite character was the caller.",
#         img_url="https://image.tmdb.org/t/p/w500/tjrX2oWRCM3Tvarz38zlZM7Uc10.jpg"
#     )
#
#     db.session.add(new_movie)
#     db.session.commit()
#
#
# with app.app_context():
#     result = db.session.execute(db.select(Movie).order_by(Movie.title))
#     all_movies = result.scalars().all()
#
# for movie in all_movies:
#     print(movie.ranking)
#
#
#
#
import requests
from pprint import pprint
API_KEY = '0b504dae79a024d4b2efc5bd6803e46a'

movie_title = "Fast and Furious"
url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_title}"




movies = requests.get(url).json()['results']
ids = [movie['id'] for movie in movies]


# movies_titles = [movie['original_title'] for movie in movies]
# releae_dates = [movie['release_date'] for movie in movies]
# # print(movies_titles, releae_dates)
# # # for movie in movies:
# # #     print(movie['release_date'])

for movie in movies:
    if movie['original_title'] == movie_title:
        title = movie['original_title']
        description = movie['overview']
        base_img_url = 'https://image.tmdb.org/t/p/original'
        img_url = f"{base_img_url}{movie['poster_path']}"
        year = movie['release_date'].split("-")[0]


        print(title, description, img_url, year)
        break

