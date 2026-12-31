# Architecture for the Assembler

# Parser 
# 1st Pass (COMPLETE)
    # need to take a file and parse it line by line
    # needs to update the look-up table based on the line if applicable
# 2nd Pass
    # create classes, one for A-instructions and another for C-instructions
    # for each line, determine the instruction type and create the appropriate instance of the class
    # encode the instruction into binary and write it to the output file
# Look-up Table (COMPLETE)
    # Populate with the predefined symbols and their corresponding addresses
    # Create an update method to add new symbols and their addresses during the first pass
# Encoder
    # Giant dictionary that maps mnemonics to their binary representations




###################################################################################

# ACTUAL IMPLEMENTATION
import supportLib as sl
from pathlib import Path
import argparse


# modify the input file path so i can input from cmd line arguments 
parser = argparse.ArgumentParser(description="Assemble a Hack .asm file.")
parser.add_argument("input_file", type=Path, help="Path to the input .asm file")
args = parser.parse_args()

input_file: Path = args.input_file

# read an input file with .asm extension line by line
# input_file = Path(__file__).parent / "pong" / "Pong.asm"
with open(input_file, "r") as f:
    lut = sl.LookUpTable()
    lcount = 0
    script: list[str]= f.readlines()

    # 1st Pass: Process each line and update the look-up table
    for line in script:
        processed_line = sl.process_line(line)
        # print(f"{processed_line}\n") # Debug line to show the processed line
        if processed_line == "empty" or processed_line == "comment":
            continue
        else:
            if processed_line[0] == "(" and processed_line[-1] == ")":
                result = lut.update(processed_line, lcount)
                if result == "label added":
                    continue
            else:
                lcount += 1
                continue

    for line in script:
        processed_line = sl.process_line(line)
        # print(f"{processed_line}\n") # Debug line to show the processed line
        if processed_line == "empty" or processed_line == "comment" or processed_line[0] == "(":
            continue
        else:
            result = lut.update(processed_line, lcount)
            lcount += 1
            continue
 
    print(f"Current LookUpTable: {lut.symbols}\n")

    # Create a new output file with .hack extension in the same directory as the input file with the same name as the input file
    output_file = input_file.with_suffix(".hack")

    # 2nd Pass: Process each line again and encode the instructions
    with open(output_file, "w") as f_out:
        for line in script:
            processed_line = sl.process_line(line)
            if processed_line == "empty" or processed_line == "comment" or processed_line[0] == "(":
                continue
            else:
                print(f"{processed_line}\n") # Debug line to show the processed line
                if processed_line[0] == "@":
                    if not(processed_line[1:].isdigit()):
                        translated_line = "@"+str(lut.get_address(processed_line[1:]))
                    else:
                        translated_line = processed_line
                    line = sl.AInstruction(translated_line)
                    print (f"AIns: {line.address}\n") # Debug line to show the A-instruction encoding
                else:
                    line = sl.CInstruction(processed_line)
                    print (f"Dest: {line.dest}, Comp: {line.comp}, Jump: {line.jump}\n") # Debug line to show the C-instruction components
                machine_code = line.encode()
                print(f"Machine Code: {machine_code}\n") # Debug line to show the machine code
                # write the machine code to the output file
                f_out.write(machine_code + "\n")