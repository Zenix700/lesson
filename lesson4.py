class Playlist:
    def __init__(self, name, tracks):
        self.name = name
        self.tracks = tracks

    def __add__(self, other):
        new_tracks = self.tracks + other.tracks
        return Playlist("Объединенный плейлист", new_tracks)

    def __str__(self):
        text = f"Плейлист: '{self.name}' (Всего треков: {len(self.tracks)})\n"
        for track in self.tracks:
            text += f"- {track}\n"
        return text


#№1
playlist1 = Playlist("Мои любимые", ["Believer", "Thunder"])
#№2
playlist2 = Playlist("Для отдыха", ["Perfect"])

#№+
playlist3 = playlist1 + playlist2

#=
print("Первый плейлист:")
print(playlist1)

print("Второй плейлист:")
print(playlist2)

print("После объединения:")
print(playlist3)