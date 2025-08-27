# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage  # private attribute for encapsulation

    # Getter for storage
    def get_storage(self):
        return self.__storage

    # Setter for storage
    def set_storage(self, storage):
        self.__storage = storage

    def make_call(self, number):
        print(f"{self.model} is calling {number}...")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.__storage}GB")


# Inherited class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, fps):
        super().__init__(brand, model, storage)
        self.fps = fps  # Frames per second for gaming performance

    def play_game(self, game):
        print(f"Playing {game} at {self.fps} FPS on {self.model}!")


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 128)
phone2 = GamingPhone("Asus", "ROG Phone 7", 256, 120)

phone1.info()
phone1.make_call("0722123456")

phone2.info()
phone2.make_call("0733987654")
phone2.play_game("Genshin Impact")
