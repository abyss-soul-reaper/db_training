from system_status import Status

class SystemContext:
    def __init__(self):
        self.status = Status.OPERATIONS

    def change_context_status(self, operation):
        self.status = operation

