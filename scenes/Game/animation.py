import src.display as display

class Animation: # ваще не ебу как это делать

    @staticmethod
    def main(scene) -> None:
        display.Display.Screen.blit(scene.assets[0], scene.assets[0].get_rect(center = display.Display.Screen.get_rect().center))