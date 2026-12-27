from app.crud.movie import MovieCRUD


def test_get_movies_pagination_and_sorting(db_session):
    all_movies = MovieCRUD.get_movies(db_session)
    assert len(all_movies) == 15

    page1 = MovieCRUD.get_movies(db_session, page=1)
    page2 = MovieCRUD.get_movies(db_session, page=2)
    assert len(page1) == 12
    assert len(page2) == 3

    newest = MovieCRUD.get_movies(db_session, status="new")
    years = [m.year for m in newest]
    assert years == sorted(years, reverse=True)


def test_get_movie_by_id(db_session):
    movie = MovieCRUD.get_movie(db_session, 1)
    assert movie is not None
    assert movie.title == "Начало"
    assert MovieCRUD.get_movie(db_session, 9999) is None
