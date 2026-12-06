class Emotion:
    def Expression(self,feeling,seasonal):
        pass

class Summer(Emotion):
    def Expression(self, feeling, seasonal):
        print(f"{seasonal} season is feel like {feeling}")

class Rainy(Emotion):
    def Expression(self, feeling, seasonal):
        print(f"{seasonal} sesona feel like {feeling}")

class Winter(Emotion):
    def Expression(self, feeling, seasonal):
        print(f"{seasonal} sesona feel like {feeling}")

if __name__ == "__main__":
    hot_season = Summer()
    rain_season = Rainy()
    cool_season = Winter()

    hot_season.Expression("deep breath of warm air—bright, loud, and full of life","Summer")
    rain_season.Expression("quiet nostalgia, soft silver light, and a gentle pause from the world","Rainy")
    cool_season.Expression("Season's gift","Winter")
