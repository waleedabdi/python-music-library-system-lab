class SongMeta(type):
    """Keep the two supported artist-count names attached to the same dictionary."""

    def __setattr__(cls, name, value):
        super().__setattr__(name, value)
        if name == "artists_count":
            super().__setattr__("artist_count", value)
        elif name == "artist_count":
            super().__setattr__("artists_count", value)


class Song(metaclass=SongMeta):
    """Represent a song and maintain library-wide song statistics."""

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
        # Updating the class attribute affects every Song instance and future count checks.
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # A list preserves discovery order while membership checks prevent duplicates.
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # A list preserves discovery order while membership checks prevent duplicates.
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # get() supplies zero for a new genre and increments existing totals.
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # get() supplies zero for a new artist and increments existing totals.
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
