class Song:
    count = 0
    songs = []
    genres = []
    artists = []
    genre_count = {}
    artists_count = {}
    artist_count = artists_count

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre
        self.add_to_songs(self)
        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artists_count(artist)

    @classmethod
    def add_to_songs(cls, song):
        cls.songs.append(song)

    @classmethod
    def all_songs(cls):
        return list(cls.songs)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        if cls.artists_count is not cls.artist_count:
            if cls.artists_count:
                cls.artist_count = cls.artists_count
            elif cls.artist_count:
                cls.artists_count = cls.artist_count

        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
        cls.artist_count = cls.artists_count
