import src.display as display

class Animation:

    @staticmethod
    def main(scene) -> None:
        scene.assets[0].blit(display.Display.Screen, (0,0))