#!/bin/bash

pushd ..
g++ -O3 -std=c++17 -fPIC -shared intcode/intcode.cpp python_test/intcode_python.cpp -o python/libintcode.so
popd 