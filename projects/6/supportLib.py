
# define a function that takes in a string which ends in \n
# for this string, remove the \n and return the string without it
# remove any leading or trailing whitespace from the string before returning it
# if the resulting string is empty, return "empty"
# else if the resulting string starts with //, return "comment"
# else return the resulting string
def process_line(line: str) -> str:
    line = line.strip()  # Remove leading and trailing whitespace
    if not line:  # Check if the line is empty
        return "empty"
    elif line.startswith("//"):  # Check if the line is a comment
        return "comment"
    else:
        return line  # Return the processed line


# create a class called LookUpTable that has a dictionary of predefined symbols as keys and their corresponding addresses as values
# create a method that takes a variable name as input and returns the following: 
    # if the variable name is in the dictionary, return its corresponding address
    # else, add the variable name to the dictionary with a new address from 16 onward and return that address
    # add an optional input for the adddress:
    #   if left blank, it will automatically assign the next available address starting from 16
    #   else, if an address is provided, it will assign that address to the variable name in the dictionary

class LookUpTable:
    def __init__(self):
        self.symbols: dict[str, int] = {
            "R0": 0,
            "R1": 1,
            "R2": 2,
            "R3": 3,
            "R4": 4,
            "R5": 5,
            "R6": 6,
            "R7": 7,
            "R8": 8,
            "R9": 9,
            "R10": 10,
            "R11": 11,
            "R12": 12,
            "R13": 13,
            "R14": 14,
            "R15": 15,
            "SCREEN": 16384,
            "KBD": 24576,
            "SP": 0,
            "LCL": 1,
            "ARG": 2,
            "THIS": 3,
            "THAT": 4,
        }
        self.next_address = 16

    def get_address(self, variable_name: str, address: int | None = None) -> int:
        if variable_name in self.symbols:
            return self.symbols[variable_name]
        else:
            if address is not None:
                self.symbols[variable_name] = address
            else:
                self.symbols[variable_name] = self.next_address
                self.next_address += 1
            return self.symbols[variable_name]

    # define a method that takes in a processed line and line count as input and returns the following:
    # if the processed line is a label, add it to the dictionary with the current line count as its address and return "label added"
    # if the processed line is an A-instruction, return "A-instruction" and the variable name is not numeric, add it to the dictionary with the next available address and return "variable added"
    def update(self, processed_line: str, line_count: int) -> str:
        if processed_line[0] == "(" and processed_line[-1] == ")":
            label = processed_line[1:-1]
            self.get_address(label, line_count)
            return "label added"
        elif processed_line[0] == "@":
            variable_name = processed_line[1:]
            if not variable_name.isdigit():
                self.get_address(variable_name)
                return "variable added"
            else:
                return "A-instruction"
        else:
            return "C-instruction"


# Build a new class called A-Instructions
# such an object is defined for strings that start with @
# the class has an attribute called address which is the integer value of the string after the @
class AInstruction:
    def __init__(self, instruction: str):
        self.address = int(instruction[1:])  # Convert the string after @ to an integer

    def encode(self) -> str:
        # Convert the address to a 15-bit binary string and prepend '0'
        return '0' + format(self.address, '015b')

# Build a new class called C-Instructions
# such an object is defined for strings that do not start with @ or (
# this class of objects have 3 attributes: dest, comp, and jump, all initialised to null
# if the string contains an =, the dest attribute is set to the string before the = and the comp attribute is set to the string after the = and jump remains as null
# if does not contain an = but contains a ;, the comp attribute is set to the string before the ; and the jump attribute is set to the string after the ; and dest remains as null
class CInstruction:
    def __init__(self, instruction: str):
        self.dest = "Null"
        self.comp = "Null"
        self.jump = "Null"

        if '=' in instruction:
            parts = instruction.split('=')
            self.dest = parts[0]
            self.comp = parts[1]
        elif ';' in instruction:
            parts = instruction.split(';')
            self.comp = parts[0]
            self.jump = parts[1]

    # write me a method called encode which holds 3 look-up tables for dest, comp, and jump mnemonics to their binary representations
    # the method should return a 16-bit binary string that starts with 111 followed by the binary representation of comp, dest, and jump in that order
    def encode(self) -> str:
        dest_table: dict[str, str] = {
            "Null": "000",
            "M":    "001",
            "D":    "010",
            "MD":   "011",
            "A":    "100",
            "AM":   "101",
            "AD":   "110",
            "AMD":  "111",
        }

        jump_table: dict[str, str] = {
            "Null": "000",
            "JGT":  "001",
            "JEQ":  "010",
            "JGE":  "011",
            "JLT":  "100",
            "JNE":  "101",
            "JLE":  "110",
            "JMP":  "111",
        }

        comp_table: dict[str, str] = {
            "0":   "0101010",
            "1":   "0111111",
            "-1":  "0111010",
            "D":   "0001100",
            "A":   "0110000",
            "!D":  "0001101",
            "!A":  "0110001",
            "-D":  "0001111",
            "-A":  "0110011",
            "D+1": "0011111",
            "A+1": "0110111",
            "D-1": "0001110",
            "A-1": "0110010",
            "D+A": "0000010",
            "D-A": "0010011",
            "A-D": "0000111",
            "D&A": "0000000",
            "D|A": "0010101",
            "M":   "1110000",
            "!M":  "1110001",
            "-M":  "1110011",
            "M+1": "1110111",
            "M-1": "1110010",
            "D+M": "1000010",
            "D-M": "1010011",
            "M-D": "1000111",
            "D&M": "1000000",
            "D|M": "1010101",
        }

        return '111' + comp_table[self.comp] + dest_table[self.dest] + jump_table[self.jump]

    