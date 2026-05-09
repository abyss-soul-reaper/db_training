class InputPipeline:
    def __init__(self, registry):
        self.registry = registry

    def execute_pipeline(self, data, schema):
        for field, value in data.items():
            if field not in schema:
                raise ValueError("THIS FIELD NOT IN YOU SCHEMA!")
            rules = schema.get(field)

            validate_value = self.execute_validation(value, rules.get("type"))
            if validate_value:
                print(1)
            else:
                print(0)

    def execute_validation(self, value, type):
        validate_handlers = self.registry.validate_handlers()
        return validate_handlers.get(type, lambda _: False)(value)





