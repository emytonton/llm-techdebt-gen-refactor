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
        self.required is a set that stores the required arguments
        self.types is a dict that stores type of every arguments.
        """
        self.arguments = {}
        self.required = set()
        self.types = {}

    def parse_arguments(self, command_string):
        """
        Parses the given command line argument string and invokes _convert_type to store 
        the parsed result in specific type in the arguments dictionary.
        Checks for missing required arguments, if any, and returns False with the missing 
        argument names, otherwise returns True.
        :param command_string: str, command line argument string
        :return tuple: (True, None) if parsing is successful, (False, missing_args) if parsing fails
        """
        tokens = shlex.split(command_string)
        cleaned_tokens = [
            token for token in tokens 
            if token != 'python' and not token.endswith('.py')
        ]

        i = 0
        while i < len(cleaned_tokens):
            token = cleaned_tokens[i]
            
            if token.startswith('--'):
                key, value = self._parse_long_flag(cleaned_tokens, i)
                i += 1 if '=' not in token and value is not True else 0 # Adjust index if value was consumed
            elif token.startswith('-'):
                key, value = self._parse_short_flag(cleaned_tokens, i)
                i += 1 if value is not True else 0
            else:
                i += 1
                continue

            self.arguments[key] = self._convert_type(key, value)
            i += 1

        missing_args = self.required - self.arguments.keys()
        if missing_args:
            return False, missing_args
        return True, None

    def _parse_long_flag(self, tokens, index):
        token = tokens[index]
        if '=' in token:
            key, value = token[2:].split('=', 1)
            return key, value
        
        key = token[2:]
        if index + 1 < len(tokens) and not tokens[index + 1].startswith('-'):
            return key, tokens[index + 1]
        return key, True

    def _parse_short_flag(self, tokens, index):
        token = tokens[index]
        key = token[1:]
        if index + 1 < len(tokens) and not tokens[index + 1].startswith('-'):
            return key, tokens[index + 1]
        return key, True

    def get_argument(self, key):
        """
        Retrieves the value of the specified argument from the arguments dictionary and returns it.
        :param key: str, argument name
        :return: The value of the argument, or None if the argument does not exist.
        """
        return self.arguments.get(key, None)

    def add_argument(self, arg, required=False, arg_type=str):
        """
        Adds an argument to self.types and self.required.
        :param arg: str, argument name
        :param required: bool, whether the argument is required, default is False
        :param arg_type: str or callable, Argument type, default is str
        """
        if required:
            self.required.add(arg)
        self.types[arg] = arg_type

    def _convert_type(self, arg, value):
        """
        Try to convert the type of input value by searching in self.types.
        :param arg: str, argument name
        :param value: str or bool, the input value in command line
        :return: converted value or original value if conversion fails
        """
        if arg not in self.types or value is True:
            return value

        target_type = self.types[arg]
        try:
            if isinstance(target_type, str):
                return self._convert_string_type(target_type, value)
            elif callable(target_type):
                return target_type(value)
        except (ValueError, TypeError):
            pass
        return value

    @staticmethod
    def _convert_string_type(target_type, value):
        if target_type == 'int':
            return int(value)
        elif target_type == 'float':
            return float(value)
        elif target_type == 'bool':
            return str(value).lower() in ('true', '1', 'yes')
        return str(value)
```