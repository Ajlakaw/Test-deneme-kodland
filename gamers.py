
class Gamer:
    def __init__(self, name, age, nickname, email):
        self.name = name
        self.age = age
        self.nickname = nickname   # 🔥 eklendi
        self.email = email         # 🔥 eklendi

        self.games = []

    def add_game(self, game):
        self.games.append(game)

    def introduce(self):
        return (  # 🔥 print yerine return
            f"Merhaba, benim adım {self.name}, ve ben {self.age} yaşındayım. "
            f"Bana her zaman {self.email} adresinden e-posta göndererek ulaşabilirsiniz. "
            f"Oyunda {self.nickname} takma adıyla beni arayın."
        )


gamer1 = Gamer("Emre", 14, "PrensEmre", "emre@gmail.com")

gamer1.add_game("Minecraft")
gamer1.add_game("Dota 2")

print(gamer1.introduce())  

print(f"{gamer1.name} şu oyunları seviyor: {', '.join(gamer1.games)}")