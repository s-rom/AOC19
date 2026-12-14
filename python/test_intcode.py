from intcode import IntcodeProgram
program = IntcodeProgram("input2.txt")

program.write(1, 12)
program.write(2, 2)

program.run_inputs([])

print(program.read(0))