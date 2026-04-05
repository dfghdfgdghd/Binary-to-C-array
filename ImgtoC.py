# Image to C by ValEasy

import sys
input_file = input("file path : ")
output_path = input("path export w name : ")
file_type = input("file type: ")

var_name = "embedded_data"

output_file = output_path + file_type

with open(input_file, "rb") as f:
    data = f.read()

with open(output_file, "w") as out:
    out.write(f"unsigned char {var_name}[{len(data)}] = {{\n")

    for i, b in enumerate(data):
        if i % 12 == 0:
            out.write("\t")

        out.write(f"0x{b:02X},")

        if i % 12 == 11:
            out.write("\n")

    out.write("\n};\n")
