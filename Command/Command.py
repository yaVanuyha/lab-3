# Команды для лифта
class Command:
    def execute(self):
        pass
    
    def undo(self):
        pass


class GoUp(Command):
    def __init__(self, elevator):
        self.elevator = elevator
        self.prev_floor = None
    
    def execute(self):
        self.prev_floor = self.elevator.floor
        if self.elevator.floor < 5:
            self.elevator.floor += 1
            print(f"Едем вверх на {self.elevator.floor} этаж")
    
    def undo(self):
        if self.prev_floor:
            self.elevator.floor = self.prev_floor
            print(f"Отмена: возврат на {self.prev_floor} этаж")


class GoDown(Command):
    def __init__(self, elevator):
        self.elevator = elevator
        self.prev_floor = None
    
    def execute(self):
        self.prev_floor = self.elevator.floor
        if self.elevator.floor > 1:
            self.elevator.floor -= 1
            print(f"Едем вниз на {self.elevator.floor} этаж")
    
    def undo(self):
        if self.prev_floor:
            self.elevator.floor = self.prev_floor
            print(f"Отмена: возврат на {self.prev_floor} этаж")


class OpenDoor(Command):
    def __init__(self, elevator):
        self.elevator = elevator
    
    def execute(self):
        self.elevator.door = "открыта"
        print("Открываем двери")
    
    def undo(self):
        self.elevator.door = "закрыта"
        print("Отмена: закрываем двери")


class CloseDoor(Command):
    def __init__(self, elevator):
        self.elevator = elevator
    
    def execute(self):
        self.elevator.door = "закрыта"
        print("Закрываем двери")
    
    def undo(self):
        self.elevator.door = "открыта"
        print("Отмена: открываем двери")


# Сам лифт
class Elevator:
    def __init__(self):
        self.floor = 1
        self.door = "закрыта"
    
    def info(self):
        print(f"Этаж: {self.floor}, Дверь: {self.door}")


# История команд
class History:
    def __init__(self):
        self.done = []  # выполненные команды
        self.undone = []  # отмененные команды
    
    def save(self, cmd):
        self.done.append(cmd)
        self.undone.clear()  # при новом действии очищаем отмененные
    
    def undo(self):
        if self.done:
            cmd = self.done.pop()
            cmd.undo()
            self.undone.append(cmd)
        else:
            print("Нечего отменять")
    
    def redo(self):
        if self.undone:
            cmd = self.undone.pop()
            cmd.execute()
            self.done.append(cmd)
        else:
            print("Нечего повторять")


# Управление лифтом
class Controller:
    def __init__(self):
        self.elevator = Elevator()
        self.history = History()
    
    def run(self, cmd):
        cmd.execute()
        self.history.save(cmd)
    
    def show(self):
        self.elevator.info()


# Главная программа
def main():
    print("=== Управление лифтом ===")
    
    ctrl = Controller()
    ctrl.show()
    
    print("\n1. Едем вверх")
    ctrl.run(GoUp(ctrl.elevator))
    ctrl.show()
    
    print("\n2. Открываем двери")
    ctrl.run(OpenDoor(ctrl.elevator))
    ctrl.show()
    
    print("\n3. Едем еще вверх")
    ctrl.run(GoUp(ctrl.elevator))
    ctrl.show()
    
    print("\n4. Закрываем двери")
    ctrl.run(CloseDoor(ctrl.elevator))
    ctrl.show()
    
    print("\n5. Едем вниз")
    ctrl.run(GoDown(ctrl.elevator))
    ctrl.show()
    
    print("\n=== Отмена команд ===")
    
    print("\nОтменяем последнюю команду:")
    ctrl.history.undo()
    ctrl.show()
    
    print("\nОтменяем еще одну:")
    ctrl.history.undo()
    ctrl.show()
    
    print("\nПовторяем команду:")
    ctrl.history.redo()
    ctrl.show()


"""
Вопрос: Как отменить несколько команд сразу?

Ответ: Можно в цикле несколько раз вызвать undo()

Ограничения:
1. Если команды связаны между собой, отмена может сломать логику
2. Нужно хранить все команды в памяти
3. Не все команды можно отменить (например, если лифт уже уехал)
"""

if __name__ == "__main__":
    main()