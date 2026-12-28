class Validation:
    '''Проверка правильности ввода переменных'''
    
    
    @staticmethod
    def CheckFloat0to1(num: float) -> bool:
        '''Проверка числа которое должно иметь значение от 0 до 1'''
        return num >= 0 and num <= 1
    
    @staticmethod
    def CheckColor(color: tuple[int, int, int]) -> bool:
        '''Проверка цвета'''
        
        for chanel in color:
            if chanel > 255 or chanel < 0:
                return False
            
        return True