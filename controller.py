from operations_enum import *
from registry        import Registry
from interface       import InterFace
from dispatcher      import Dispatcher
from data_handler    import DataHandler
from context         import SystemContext

class Controller:
    def __init__(self):
        self.interface      = InterFace()
        self.registry       = Registry(self)
        self.system_context = SystemContext()
        self.insert_handler = DataHandler()
        self.dispatcher     = Dispatcher(self.registry)

    def select_operation(self):
        operation = self.interface.select_operation(self.system_context.status)
        return operation
    
    def run_cycle(self):
        while True:
            operation = self.select_operation()
            
            self.dispatcher.execute(operation)

Controller().run_cycle()



