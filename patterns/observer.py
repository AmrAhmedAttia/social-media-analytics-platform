class Observer:
    def update(self, message):
        pass


class LoggerObserver(Observer):
    def update(self, message):
        print(f"Logger: {message}")


class AnalyticsObserver(Observer):
    def update(self, message):
        print(f"Analytics Updated: {message}")


class PostSubject:
    def __init__(self):
        self.observers = []


    def add_observer(self, observer):
        self.observers.append(observer)


    def notify_observers(self, message):
        for observer in self.observers:
            observer.update(message)