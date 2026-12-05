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
        Parses the given command line argument string and invoke _convert_type to 
        stores the parsed result in specific type in the arguments dictionary.
        Checks for missing required arguments, if any, and returns False with 
        the missing argument names, otherwise returns True.
        :param command_string: str, command line argument string, 
            formatted like "python script.py --arg1=value1 -arg2 value2 --option1 -option2"
        :return tuple: (True, None) if parsing is successful, (False, missing_args) 
            if parsing fails, where missing_args is a set of the missing argument names.
        """
        tokens = command_string.split()
        # Skip the first two tokens: "python" and "script.py"
        args_tokens = tokens[2:]
        
        i = 0
        while i < len(args_tokens):
            token = args_tokens[i]
            if token.startswith('--'):
                if '=' in token:
                    # Handle --key=value
                    key, value = token[2:].split('=', 1)
                    self.arguments[key] = self._convert_type(key, value)
                else:
                    # Handle --key value or --flag
                    key = token[2:]
                    if i + 1 < len(args_tokens) and not args_tokens[i + 1].startswith('-'):
                        self.arguments[key] = self._convert_type(key, args_tokens[i + 1])
                        i += 1
                    else:
                        self.arguments[key] = True
            elif token.startswith('-'):
                # Handle -key value or -flag
                key = token[1:]
                if i + 1 < len(args_tokens) and not args_tokens[i + 1].startswith('-'):
                    self.arguments[key] = self._convert_type(key, args_tokens[i + 1])
                    i += 1
                else:
                    self.arguments[key] = True
            i += 1

        missing_args = self.required - set(self.arguments.keys())
        if missing_args:
            return False, missing_args
        return True, None

    def get_argument(self, key):
        """
        Retrieves the value of the specified argument from the arguments dictionary.
        :param key: str, argument name
        :return: The value of the argument, or None if the argument does not exist.
        """
        return self.arguments.get(key)

    def add_argument(self, arg, required=False, arg_type=str):
        """
        Adds an argument to self.types and self.required.
        :param arg: str, argument name
        :param required: bool, whether the argument is required, default is False
        :param arg_type: str or type, Argument type, default is str
        """
        self.types[arg] = arg_type
        if required:
            self.required.add(arg)

    def _convert_type(self, arg, value):
        """
        Try to convert the type of input value by searching in self.types.
        :param arg: str, argument name
        :param value: str, the input value in command line
        :return: converted value if successful, or the input value otherwise
        """
        target_type = self.types.get(arg)
        if target_type is None:
            return value

        # Map string representations of types to actual Python types
        type_mapping = {
            'int': int,
            'float': float,
            'bool': lambda x: x.lower() == 'true',
            'str': str
        }

        if isinstance(target_type, str) and target_type in type_mapping:
            target_type = type_mapping[target_type]

        try:
            return target_type(value)
        except (ValueError, TypeError):
            return value
