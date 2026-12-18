cmake_minimum_required(VERSION 3.20)
project(ia_ffi_sample LANGUAGES CXX)

add_library(ia_ffi_sample SHARED src/document.cpp)
target_include_directories(ia_ffi_sample PUBLIC include)
target_compile_features(ia_ffi_sample PRIVATE cxx_std_17)
set_target_properties(ia_ffi_sample PROPERTIES CXX_VISIBILITY_PRESET hidden)
set_target_properties(ia_ffi_sample PROPERTIES
    LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}"
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}"
)
