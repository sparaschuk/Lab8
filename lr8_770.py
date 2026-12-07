def read_lines_without_newline(filename):
    with open(filename,"r",encoding="utf-8") as f:
        lines=f.readlines()
    return[line.rstrip("\n") for line in lines]


result=read_lines_without_newline("input.txt")
print(result)