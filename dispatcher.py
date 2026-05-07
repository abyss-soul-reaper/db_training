from operations_config import OPERATIONS_CONFIG

class Dispatcher:
    def __init__(self, registry):
        self.registry          = registry
        self.operations_config = OPERATIONS_CONFIG

    # ====             DATA SOURCE EXECUTE           ====
    def data_source_execute(self, operation, config):
        if not config:
            raise ValueError(f"Invalid operation: {operation}")

        handlers = self.registry.data_source_handlers()
        if operation not in handlers:
            raise ValueError(f"Invalid operation: {operation}")
        
        try:
            data = handlers[operation]()
            return data
        except Exception as e:
            raise RuntimeError(e)
        
    # ====           DATA OPERATION EXECUTE           ====
    def data_operation_execute(self, operation, config, data):
        if not config:
            raise ValueError(f"Invalid operation: {operation}")

        handlers = self.registry.data_operation_handlers()
        if operation not in handlers:
            raise ValueError(f"Invalid operation: {operation}")
        
        try:
            handlers[operation](data)
        except Exception as e:
            raise RuntimeError(e)
        
    # ====          SYSTEM OPERATION EXECUTE           ====
    def system_operation_execute(self, operation, config):
        if not config:
            raise ValueError(f"Invalid operation: {operation}")

        handlers = self.registry.system_operation_handler()

        try:
            handlers(operation)
        except Exception as e:
            raise RuntimeError(e)

    # ====             DISPATCHER EXECUTE              ====
    def execute(self, operation):
        config = self.operations_config.get(operation)

        if not config:
            raise ValueError(f"Invalid operation: {operation}")

        current_data = None

        # ==== SYSTEM OPERATION EXECUTE ====
        if config.get("SYSTEM_OPERATION"):
            self.system_operation_execute(operation, config)

        # ==== DATA SOURCE EXECUTE ====
        if config.get("DATA_SOURCE"):
            current_data = self.data_source_execute(operation, config)

        # ==== DATA OPERATION EXECUTE ====
        if config.get("DATA_OPERATION"):
            self.data_operation_execute(operation, config, current_data)





