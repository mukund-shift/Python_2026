# Write your solution here:

class Series:
    def __init__(self, title: str, season_count: int, genres: list):
        self.title = title
        self.season_count = season_count
        self.genres = genres
        self.ratings = []

    def __str__(self):
        genres_str = ", ".join(self.genres)
        try:
            ratings_str = f"{len(self.ratings)} ratings, average {(sum(self.ratings)/len(self.ratings)):.1f} points"
        except ZeroDivisionError:
            ratings_str = "no ratings"
        output = f"{self.title} ({self.season_count} seasons)\ngenres: {genres_str}\n{ratings_str}"
        return output

    def rate(self, rating: int):
        self.ratings.append(rating)

def minimum_grade(rating: float, series_list: list):
    matches = []
    for series in series_list:
        avg = sum(series.ratings)/len(series.ratings)
        if avg >= rating:
            matches.append(series)
    return matches

def includes_genre(genre: str, series_list: list):
    matches = []
    for series in series_list:
        if genre in series.genres:
            matches.append(series)
    return matches

if __name__ == "__main__":
    s1 = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
    s1.rate(5)

    s2 = Series("South Park", 24, ["Animation", "Comedy"])
    s2.rate(3)

    s3 = Series("Friends", 10, ["Romance", "Comedy"])
    s3.rate(2)

    series_list = [s1, s2, s3]

    print("a minimum grade of 4.5:")
    for series in minimum_grade(4.5, series_list):
        print(series.title)

    print("genre Comedy:")
    for series in includes_genre("Comedy", series_list):
        print(series.title)