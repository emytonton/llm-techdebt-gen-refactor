```python
class ArgumentParser:
    """
    This is a class for parsing command line arguments to a dictionary.
    """

    def __init__(self):
        """
        Initialize the fields.
        self.arguments is a dict that stores the args in a command line
        self.required is a set that stores the required arguments
        self.types is a dict that stores type of every arguments.
        >>> parser = ArgumentParser()
        >>> parser.arguments
        {}
        >>> parser.required
        set()
        >>> parser.types
        {}
        """
        self.arguments = {}
        self.required = set()
        self.types = {}

    def parse_arguments(self, command_string):
        """
        Parses the given command line argument string and invoke _convert_type to stores the parsed result in specific type in the arguments dictionary.
        Checks for missing required arguments, if any, and returns False with the missing argument names, otherwise returns True.
        :param command_string: str, command line argument string, formatted like "python script.py --arg1=value1 -arg2 value2 --option1 -option2"
        :return tuple: (True, None) if parsing is successful, (False, missing_args) if parsing fails,
            where missing_args is a set of the missing argument names which are str.
        >>> parser = ArgumentParser()
        >>> parser.parse_arguments("python script.py --arg1=value1 -arg2 value2 --option1 -option2")
        (True, None)
        >>> parser.arguments
        {'arg1': 'value1', 'arg2': 'value2', 'option1': True, 'option2': True}
        """
        self.arguments = {}
        tokens = command_string.split()
        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token.startswith('--'):
                # Long option: --name=value or --name value
                key = token[2:]
                if '=' in key:
                    key, value = key.split('=', 1)
                else:
                    # Peek next token for value
                    if i + 1 < len(tokens) and not tokens[i + 1].startswith('-'):
                        value = tokens[i + 1]
                        i += 1
                    else:
                        value = True
                self.arguments[key] = self._convert_type(key, value)
            elif token.startswith('-'):
                # Short option: -name=value or -name value
                key = token[1:]
                if '=' in key:
                    key, value = key.split('=', 1)
                else:
                    if i + 1 < len(tokens) and not tokens[i + 1].startswith('-'):
                        value = tokens[i + 1]
                        i += 1
                    else:
                        value = True
                self.arguments[key] = self._convert_type(key, value)
            # Non-option tokens (e.g., command, script) are ignored
            i += 1

        missing = self.required - set(self.arguments.keys())
        if missing:
            return False, missing
        return True, None

    def get_argument(self, key):
        """
        Retrieves the value of the specified argument from the arguments dictionary and returns it.
        :param key: str, argument name
        :return: The value of the argument, or None if the argument does not exist.
        >>> parser = ArgumentParser()
        >>> parser.arguments = {'arg1': 'value1', 'arg2': 'value2', 'option1': True, 'option2': True}
        >>> parser.get_argument('arg2')
        'value2'
        >>> parser.get_argument('missing') is None
        True
        """
        return self.arguments.get(key)

    def add_argument(self, arg, required=False, arg_type=str):
        """
        Adds an argument to self.types and self.required.
        Check if it is a required argument and store the argument type.
        If the argument is set as required, it will be added to the required set.
        The argument type and name are stored in the types dictionary as key-value pairs.
        :param arg: str, argument name
        :param required: bool, whether the argument is required, default is False
        :param arg_type: type or str, Argument type, default is str
        >>> parser = ArgumentParser()
        >>> parser.add_argument('arg1', True, 'int')
        >>> parser.required
        {'arg1'}
        >>> parser.types
        {'arg1': 'int'}
        """
        self.types[arg] = arg_type
        if required:
            self.required.add(arg)

    def _convert_type(self, arg, value):
        """
        Try to convert the type of input value by searching in self.types.
        :param arg: str, argument name
        :param value: the input value from command line (str or bool for flags)
        :return: converted value if conversion succeeds, otherwise the original value
        >>> parser = ArgumentParser()
        >>> parser.types = {'arg1': int}
        >>> parser._convert_type('arg1', '21')
        21
        >>> parser.types = {'arg2': 'float'}
        >>> parser._convert_type('arg2', '3.14')
        3.14
        >>> parser._convert_type('unknown', 'value')
        'value'
        """
        if arg not in self.types:
            return value

        type_spec = self.types[arg]
        # Resolve type callable from string or use directly if callable
        if isinstance(type_spec, str):
            type_map = {'int': int, 'float': float, 'str': str, 'bool': bool}
            type_callable = type_map.get(type_spec)
            if type_callable is None:
                return value
        elif callable(type_spec):
            type_callable = type_spec
        else:
            return value

        try:
            # Special handling for bool to avoid bool('False') == True
            if type_callable is bool and isinstance(value, str):
                lowered = value.lower()
                if lowered in ('true', '1', 'yes', 'on'):
                    return True
                if lowered in ('false', '0', 'no', 'off'):
                    return False
                return value
            return type_callable(value)
        except (ValueError, TypeError):
            return value
```