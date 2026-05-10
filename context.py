from system_operation import Operation

class SystemContext:
    def __init__(self):
        self.operation     = Operation.OPERATIONS
        self.old_operation =                 None

    def change_context_operation(self, operation):
        self.old_operation = self.operation
        self.operation = operation

    def nav_back_operation(self):
        self.operation = self.old_operation

