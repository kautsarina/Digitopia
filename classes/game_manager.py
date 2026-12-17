from classes.difficulty import EasyLevel, MediumLevel, HardLevel


class GameManager:
    def __init__(self):
        self._session = None

    def choose_level(self, level_name):
        levels = {
            "Easy": EasyLevel,
            "Medium": MediumLevel,
            "Hard": HardLevel
        }
        level_class = levels.get(level_name)
        if level_class is None:
            raise ValueError("Level tidak dikenal.")
        self._session = level_class()
        return self._session

    def get_session(self):
        return self._session

    def submit_guess(self, number):
        if self._session is None:
            return "Mulai permainan terlebih dahulu."
        return self._session.check_guess(number)
