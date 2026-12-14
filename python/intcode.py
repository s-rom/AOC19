import ctypes

lib = ctypes.CDLL("./libintcode.so")

lib.intcode_load_program.argtypes = [ctypes.c_char_p]
lib.intcode_load_program.restype = ctypes.c_void_p

lib.intcode_run.argtypes = [
    ctypes.c_void_p,
    ctypes.POINTER(ctypes.c_int64),
    ctypes.c_int64,
    ctypes.c_int,
]
lib.intcode_run.restype = ctypes.c_int

lib.intcode_read_memory.argtypes = [ctypes.c_void_p, ctypes.c_int64]
lib.intcode_read_memory.restype = ctypes.c_int64


lib.intcode_write_memory.argtypes = [ctypes.c_void_p, ctypes.c_int64, ctypes.c_int64]
lib.intcode_write_memory.restype = None


lib.intcode_free.argtypes = [ctypes.c_void_p]
lib.intcode_free.restype = None

lib.intcode_get_output.argtypes = [ctypes.c_void_p]
lib.intcode_get_output.restype = ctypes.POINTER(ctypes.c_int64)

lib.intcode_get_output_length.argtypes = [ctypes.c_void_p]
lib.intcode_get_output_length.restype = ctypes.c_int64


class IntcodeProgram:

    handle = None

    def __init__(self, file_path):
        self.handle = lib.intcode_load_program(ctypes.c_char_p(file_path.encode("utf-8")))

    def __del__(self):
        lib.intcode_free(self.handle)

    def run_inputs(self, inputs):
        arr = (ctypes.c_int64 * len(inputs))(*inputs) if inputs else None
        n = len(inputs) if inputs else 0
        return lib.intcode_run(self.handle, arr, n, 0)


    def write(self, position, value):
        lib.intcode_write_memory(self.handle, position, value)

    def read(self,position):
        return lib.intcode_read_memory(self.handle, position)

    def get_output(self):
        output = None
        ptr = lib.intcode_get_output(self.handle)
        n = lib.intcode_get_output_length(self.handle)

        if ptr and n > 0:
            output = [ptr[i] for i in range(n)] 
        
        return output