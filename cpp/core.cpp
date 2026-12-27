// Compiled part of the package. For now it only proves that the build works;
// the clearing kernel follows in milestone M5.
#include <pybind11/pybind11.h>

PYBIND11_MODULE(_core, m) {
    m.doc() = "Compiled kernels of the contagion package";
    m.def("version", [] { return CONTAGION_VERSION; }, "Version the extension was built from.");
}
