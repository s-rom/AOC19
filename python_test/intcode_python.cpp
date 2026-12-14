#include <cstdint>
#include "../intcode/intcode.h"

extern "C" {

    void* intcode_load_program(const char* file_path) {
        auto* program = new intcode::IntcodeProgram (
            intcode::IntcodeProgram::parseFromFile(file_path));
        program->prompt_user_input = false;
        program->print_output = false;
        return static_cast<void*>(program);
    }

    int intcode_run(void* handle, const int64_t* inputs, int64_t length, int wait_on_output) {
        if (!handle) return -1;
        auto* vm = static_cast<intcode::IntcodeProgram*>(handle);

        for (int64_t i = 0; i < length; ++i) {
            vm->input_queue.push(inputs[i]);
        }

        auto state = vm->sync_execute(wait_on_output != 0);
        switch (state) {
            case intcode::StopState::HALTED:            return 0;
            case intcode::StopState::WAITING_FOR_INPUT: return 1;
            case intcode::StopState::OUTPUT:            return 2;
            default:                                    return -1;
        }
    }

    void intcode_write_memory(void* handle, int64_t position, int64_t value) {
        if (!handle) return;
        auto* vm = static_cast<intcode::IntcodeProgram*>(handle);
        vm->write_memory(position, value);
    }

    int64_t intcode_read_memory(void* handle, int64_t addr) {
        if (!handle) return 0;
        auto* vm = static_cast<intcode::IntcodeProgram*>(handle);
        return vm->read_memory(addr);
    }

    void intcode_free(void* handle) {
        delete static_cast<intcode::IntcodeProgram*>(handle);
    }

    int64_t* intcode_get_output(void* handle) {
        auto* vm = static_cast<intcode::IntcodeProgram*>(handle);
        return static_cast<int64_t*>(vm->output.data()); 
    }


    int64_t intcode_get_output_length(void* handle) {
        auto* vm = static_cast<intcode::IntcodeProgram*>(handle);
        return static_cast<int64_t>(vm->output.size()); 
    }

}