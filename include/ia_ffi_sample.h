#pragma once

#include <stddef.h>

#if defined(_WIN32)
#  if defined(IA_FFI_SAMPLE_BUILD)
#    define IA_API __declspec(dllexport)
#  else
#    define IA_API __declspec(dllimport)
#  endif
#else
#  define IA_API __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif

typedef struct ia_document ia_document;

IA_API int ia_abi_version(void);
IA_API ia_document* ia_document_create(const char* utf8, size_t size);
IA_API const char* ia_document_data(const ia_document* document);
IA_API size_t ia_document_size(const ia_document* document);
IA_API void ia_document_free(ia_document* document);

#ifdef __cplusplus
}
#endif
