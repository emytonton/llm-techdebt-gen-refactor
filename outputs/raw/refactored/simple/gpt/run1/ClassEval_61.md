```python
import random
from typing import List, Optional


class MusicPlayer:
    """
    A music player that provides playback control, playlist management, and volume settings.
    """

    def __init__(self) -> None:
        """
        Initializes the music player with an empty playlist, no current song, and a default volume of 50.
        """
        self.playlist: List[str] = []
        self.current_song: Optional[str] = None
        self.volume: int = 50

    def add_song(self, song: str) -> None:
        """
        Adds a song to the playlist.
        :param song: The song to add to the playlist.
        >>> musicPlayer = MusicPlayer()
        >>> musicPlayer.add_song("song1")
        >>> musicPlayer.playlist
        ['song1']
        """
        self.playlist.append(song)

    def remove_song(self, song: str) -> None:
        """
        Removes a song from the playlist.
        :param song: The song to remove from the playlist.
        >>> musicPlayer = MusicPlayer()
        >>> musicPlayer.playlist = ["song1", "song2"]
        >>> musicPlayer.remove_song("song1")
        >>> musicPlayer.playlist
        ['song2']
        """
        if song in self.playlist:
            self.playlist.remove(song)

    def play(self) -> Optional[str]:
        """
        Plays the current song in the playlist.
        :return: The current song in the playlist, or False if there is no current song.
        >>> musicPlayer = MusicPlayer()
        >>> musicPlayer.playlist = ["song1", "song2"]
        >>> musicPlayer.current_song = "song1"
        >>> musicPlayer.play()
        'song1'
        """
        return self.current_song if self.current_song is not None else False

    def stop(self) -> bool:
        """
        Stops the current song in the playlist.
        :return: True if the current song was stopped, False if there was no current song.
        >>> musicPlayer = MusicPlayer()
        >>> musicPlayer.playlist = ["song1", "song2"]
        >>> musicPlayer.current_song = "song1"
        >>> musicPlayer.stop()
        True
        """
        if self.current_song is not None:
            self.current_song = None
            return True
        return False

    def _get_current_index(self) -> Optional[int]:
        """
        Helper method to get the index of the current song in the playlist.
        :return: The index of the current song, or None if not found or playlist is empty.
        """
        if self.current_song is None or not self.playlist:
            return None
        try:
            return self.playlist.index(self.current_song)
        except ValueError:
            return None

    def switch_song(self) -> bool:
        """
        Switches to the next song in the playlist.
        :return: True if the next song was switched to, False if there was no next song.
        >>> musicPlayer = MusicPlayer()
        >>> musicPlayer.playlist = ["song1", "song2"]
        >>> musicPlayer.current_song = "song1"
        >>> musicPlayer.switch_song()
        True
        """
        current_index = self._get_current_index()
        if current_index is None:
            return False
        if current_index + 1 < len(self.playlist):
            self.current_song = self.playlist[current_index + 1]
            return True
        return False

    def previous_song(self) -> bool:
        """
        Switches to the previous song in the playlist.
        :return: True if the previous song was switched to, False if there was no previous song.
        >>> musicPlayer = MusicPlayer()
        >>> musicPlayer.playlist = ["song1", "song2"]
        >>> musicPlayer.current_song = "song2"
        >>> musicPlayer.previous_song()
        True
        """
        current_index = self._get_current_index()
        if current_index is None:
            return False
        if current_index - 1 >= 0:
            self.current_song = self.playlist[current_index - 1]
            return True
        return False

    def set_volume(self, volume: int) -> bool:
        """
        Sets the volume of the music player, if the volume is between 0 and 100 is valid.
        :param volume: The volume to set the music player to.
        :return: True if the volume was set, False if the volume was invalid.
        >>> musicPlayer = MusicPlayer()
        >>> musicPlayer.set_volume(50)
        >>> musicPlayer.volume
        50
        """
        if 0 <= volume <= 100:
            self.volume = volume
            return True
        return False

    def shuffle(self) -> bool:
        """
        Shuffles the playlist.
        :return: True if the playlist was shuffled, False if the playlist was empty.
        >>> musicPlayer = MusicPlayer()
        >>> musicPlayer.playlist = ["song1", "song2"]
        >>> musicPlayer.shuffle()
        True
        """
        if not self.playlist:
            return False
        random.shuffle(self.playlist)
        return True
```