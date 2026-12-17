from classes.game import GameSession

class EasyLevel(GameSession):
    def __init__(self):
        super().__init__("Easy", 1, 10, 10, 100, 5)

    def calculate_score(self):
        return max(0, 100 - self._attempt_count * 5)

class MediumLevel(GameSession):
    def __init__(self):
        super().__init__("Medium", 1, 50, 7, 150, 10)

    def calculate_score(self):
        return max(0, 150 - self._attempt_count * 10)

class HardLevel(GameSession):
    def __init__(self):
        super().__init__("Hard", 1, 100, 5, 200, 20)

    def calculate_score(self):
        return max(0, 200 - self._attempt_count * 20)
