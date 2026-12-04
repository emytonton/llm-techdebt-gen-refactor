```python
import shlex


class ArgumentParser:
    """
    This is a class for parsing command line arguments to a dictionary.
    """

    def __init__(self):
        """
        Initialize the fields.
        self.arguments is a dict that stores the args in a command line
        self.requried is a set that stores the required arguments
        self.types is a dict that stores type of every arguments.
        >>> parser.arguments
        {'key1': 'value1', 'option1': True}
        >>> parser.required
        {'arg1'}
        >>> parser.types
        {'arg1': 'type1'}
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
        >>> parser.parse_arguments("python script.py --arg1=value1 -arg2 value2 --option1 -option2")
        (True, None)
        >>> parser.arguments
        {'arg1': 'value1', 'arg2': 'value2', 'option1': True, 'option2': True}
        """
        tokens = shlex.split(command_string)
        # Skip script name if present (e.g., python script.py ...)
        if tokens and not tokens[0].startswith('-'):
            tokens = tokens[1:]
            if tokens and tokens[0].endswith('.py') or (len(tokens) > 0 and '/' in tokens[0] or '\\' in tokens[0]):
                # If the first token looked like a script name or executable
                pass
            # Usually, standard python invocation has python script.py, so we can skip the first two if it's python
            # Let's be robust: if tokens[0] is 'python' or ends with '.py', we might skip. 
            # A common pattern is skipping until we see a token starting with '-'
        
        cleaned_tokens = []
        skip_next = False
        for i, token in enumerate(tokens):
            if token == 'python' or token.endswith('.py'):
                continue
            cleaned_tokens.append(token)

        i = 0
        while i < len(cleaned_tokens):
            token = cleaned_tokens[i]
            if token.startswith('--'):
                if '=' in token:
                    key, value = token[2:].split('=', 1)
                    self.arguments[key] = self._convert_type(key, value)
                else:
                    key = token[2:]
                    # Check if next token is a value or another flag
                    if i + 1 < len(cleaned_tokens) and not cleaned_tokens[i + 1].startswith('-'):
                        value = cleaned_tokens[i + 1]
                        self.arguments[key] = self._convert_type(key, value)
                        i += 1
                    else:
                        self.arguments[key] = self._convert_type(key, True)
            elif token.startswith('-'):
                key = token[1:]
                if i + 1 < len(cleaned_tokens) and not cleaned_tokens[i + 1].startswith('-'):
                    value = cleaned_tokens[i + 1]
                    self.arguments[key] = self._convert_type(key, value)
                    i += 1
                else:
                    self.arguments[key] = self._convert_type(key, True)
            i += 1

        missing_args = set()
        for req in self.required:
            if req not in self.arguments:
                missing_args.add(req)

        if missing_args:
            return False, missing_args
        return True, None

    def get_argument(self, key):
        """
        Retrieves the value of the specified argument from the arguments dictionary and returns it.
        :param key: str, argument name
        :return: The value of the argument, or None if the argument does not exist.
        >>> parser.arguments
        {'arg1': 'value1', 'arg2': 'value2', 'option1': True, 'option2': True}
        >>> parser.get_argument('arg2')
        'value2'
        """
        return self.arguments.get(key, None)

    def add_argument(self, arg, required=False, arg_type=str):
        """
        Adds an argument to self.types and self.required.
        Check if it is a required argument and store the argument type.
        If the argument is set as required, it wull be added to the required set.
        The argument type and name are stored in the types dictionary as key-value pairs.
        :param arg: str, argument name
        :param required: bool, whether the argument is required, default is False
        :param arg_type:str, Argument type, default is str
        >>> parser.add_argument('arg1', True, 'int')
        >>> parser.required
        {'arg1'}
        >>> parser.types
        {'arg1': 'int'}
        """
        if required:
            self.required.add(arg)
        self.types[arg] = arg_type

    def _convert_type(self, arg, value):
        """
        Try to convert the type of input value by searching in self.types.
        :param value: str, the input value in command line
        :return: return corresponding value in self.types if convert successfully, or the input value oherwise
        >>> parser.types
        {'arg1': int}
        >>> parser._convert_type('arg1', '21')
        21
        """
        if arg in self.types and value is not True:
            target_type = self.types[arg]
            try:
                if isinstance(target_type, str):
                    if target_type == 'int':
                        return int(value)
                    elif target_type == 'float':
                        return float(value)
                    elif target_type == 'bool':
                        return str(value).lower() in ('true', '1', 'yes')
                    else:
                        return str(value)
                elif callable(target_type):
                    return target_type(value)
            except (ValueError, TypeError):
                pass
        return value
```