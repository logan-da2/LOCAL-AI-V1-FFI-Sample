#define IA_FFI_SAMPLE_BUILD
#include "ia_ffi_sample.h"

#include <new>
#include <string>

struct ia_document {
    std::string text;
};

extern "C" IA_API int ia_abi_version(void) {
    return 1;
}

extern "C" IA_API ia_document* ia_document_create(const char* utf8, size_t size) {
    if (utf8 == nullptr && size != 0) {
        return nullptr;
    }
    try {
        return new ia_document{std::string(utf8 == nullptr ? "" : utf8, size)};
    } catch (const std::bad_alloc&) {
        return nullptr;
    }
}

extern "C" IA_API const char* ia_document_data(const ia_document* document) {
    return document == nullptr ? nullptr : document->text.data();
}

extern "C" IA_API size_t ia_document_size(const ia_document* document) {
    return document == nullptr ? 0 : document->text.size();
}

extern "C" IA_API void ia_document_free(ia_document* document) {
    delete document;
}
