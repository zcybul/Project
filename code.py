import requests
from bs4 import BeautifulSoup
import pandas as pd
import csv
# comparison of imdb, rottentomatoes, metacritic for movie reviews
# using api??
# rt = requests.get('https://www.rottentomatoes.com')
# print(rt.status_code)


# for imdb database
with open('title.basics.tsv', encoding='utf-8') as file:
    df = pd.read_csv(file, sep="\t", usecols=['tconst', 'titleType',	'originalTitle', 'startYear', 'runtimeMinutes',	'genres'], na_values='\\N', quoting=3)

    #title type has to be movie, only taking movies
    df['titleType'].value_counts()
    # merge then drops
    # df = df[df["titleType"] == "movie"]

with open('title.ratings.tsv', encoding='utf-8') as file:
    df = pd.read_csv(file, sep="\t", usecols=['tconst',	'averageRating', 'numVotes'], na_values='\\N', quoting=3)



dom = requests.get('https://www.theguardian.com/film/2019/sep/13/100-best-films-movies-of-the-21st-century')
