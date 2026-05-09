from operations_enum import *
from registry        import Registry
from interface       import InterFace
from dispatcher      import Dispatcher
from data_handler    import DataHandler
from context         import SystemContext
from input_pipeline  import InputPipeline
from employee_schema import *

class Controller:
    def __init__(self):
        self.interface      = InterFace()
        self.data_handler   = DataHandler()
        self.registry       = Registry(self)
        self.system_context = SystemContext()
        self.dispatcher     = Dispatcher(self.registry)
        self.input_pipeline = InputPipeline(self.registry)

    def select_operation(self):
        operation = self.interface.select_operation(self.system_context.status)
        return operation
    
    def run_cycle(self):
        while True:
            operation = self.select_operation()
            
            self.dispatcher.execute(operation)

# Controller().run_cycle()

name = {"first_name": "yasseen"}
Controller().input_pipeline.execute_pipeline(name, EMPLOYEE_SCHEMA)

# data = Controller().interface.update_works_with_data()
# Controller().data_handler.update_works_with_data(data)



