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
        Parses the given command line argument string and invoke _convert_type to stores 
        the parsed result in specific type in the arguments dictionary.
        Checks for missing required arguments, if any, and returns False with the 
        missing argument names, otherwise returns True.
        
        :param command_string: str, command line argument string
        :return tuple: (True, None) if parsing is successful, (False, missing_args) if parsing fails
        """
        tokens = command_string.split()[2:]
        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token.startswith('-'):
                if '=' in token:
                    # Handle --arg=value or -arg=value
                    key_part, value = token.split('=', 1)
                    key = key_part.lstrip('-')
                else:
                    # Handle --arg value or --option (flag)
                    key = token.lstrip('-')
                    if i + 1 < len(tokens) and not tokens[i + 1].startswith('-'):
                        value = tokens[i + 1]
                        i += 1
                    else:
                        value = True
                
                self.arguments[key] = self._convert_type(key, value)
            i += 1

        missing_args = self.required - set(self.arguments.keys())
        if missing_args:
            return (False, missing_args)
        
        return (True, None)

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
        :param arg_type: Any, Argument type constructor, default is str
        """
        self.types[arg] = arg_type
        if required:
            self.required.add(arg)

    def _convert_type(self, arg, value):
        """
        Try to convert the type of input value by searching in self.types.
        
        :param arg: str, the argument name
        :param value: Any, the input value in command line
        :return: converted value if successful, or the original value otherwise
        """
        if arg in self.types and isinstance(value, str):
            try:
                # Attempt to call the type constructor (e.g., int('21'))
                return self.types[arg](value)
            except (ValueError, TypeError):
                return value
        return value
