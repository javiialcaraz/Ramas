class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.14 * self.radio * self.radio

    def circunferencia(self):
        return 2 * 3.14 * self.radio
