from functools import wraps

validators = {}

def field_validator(field_name):
    def decorator(func):
        func._is_field_validator = True
        func._field = field_name
        return func
    return decorator

class BaseModel:
    def __init__(self, **data):
        self.__dict__.update(data)
        # run field validators if any
        for attr_name in dir(self.__class__):
            attr = getattr(self.__class__, attr_name)
            if callable(attr) and getattr(attr, '_is_field_validator', False):
                field = attr._field
                val = getattr(self, field)
                res = attr(self.__class__, val)
                # validator may raise
                setattr(self, field, res)

    def model_dump(self):
        # return a dict of public fields (no private)
        return {k: v for k, v in self.__dict__.items() if not k.startswith('_')}
