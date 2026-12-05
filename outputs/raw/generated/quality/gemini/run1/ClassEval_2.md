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
        """
        tokens = shlex.split(command_string)
        # Skip the script name if present and looks like a script/python command
        if tokens and not tokens[0].startswith("-"):
            tokens = tokens[1:]

        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token.startswith("-"):
                # Clean leading dashes to get the argument name
                arg_name = token.lstrip("-")

                # Check if it's in --key=value format
                if "=" in arg_name:
                    arg_name, value = arg_name.split("=", 1)
                    self.arguments[arg_name] = self._convert_type(arg_name, value)
                    i += 1
                elif i + 1 < len(tokens) and not tokens[i + 1].startswith("-"):
                    # Next token is the value
                    value = tokens[i + 1]
                    self.arguments[arg_name] = self._convert_type(arg_name, value)
                    i += 2
                else:
                    # It's a flag (boolean option)
                    self.arguments[arg_name] = self._convert_type(arg_name, True)
                    i += 1
            else:
                i += 1

        # Check for missing required arguments
        missing_args = {req for req in self.required if req not in self.arguments}
        if missing_args:
            return False, missing_args

        return True, None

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
        Check if it is a required argument and store the argument type.
        If the argument is set as required, it will be added to the required set.
        The argument type and name are stored in the types dictionary as key-value pairs.
        :param arg: str, argument name
        :param required: bool, whether the argument is required, default is False
        :param arg_type: type or str, Argument type, default is str
        """
        if required:
            self.required.add(arg)
        self.types[arg] = arg_type

    def _convert_type(self, arg, value):
        """
        Try to convert the type of input value by searching in self.types.
        :param arg: str, the argument name
        :param value: str or bool, the input value in command line
        :return: return corresponding value in self.types if convert successfully, or the input value otherwise
        """
        if arg not in self.types:
            return value

        target_type = self.types[arg]

        # If target_type is stored as a string name (e.g., 'int'), convert it to the actual type object
        if isinstance(target_type, str):
            try:
                target_type = __builtins__[target_type]
            except (KeyError, TypeError):
                pass

        try:
            if callable(target_type):
                # Handle boolean conversion properly if type is bool
                if target_type is bool and isinstance(value, str):
                    return value.lower() in ("true", "1", "yes", "t", "y")
                return target_type(value)
        except (ValueError, TypeError):
            pass

        return value
```