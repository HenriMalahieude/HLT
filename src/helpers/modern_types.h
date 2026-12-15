#ifndef __HLT_MODERN_TYPES_H__
#define __HLT_MODERN_TYPES_H__

#include <stdbool.h>
#include <stdint.h>

typedef int8_t      i8;
typedef int16_t     i16;
typedef int32_t     i32;
typedef int64_t     i64;
//typedef ptrdiff_t   isize; //unused

typedef uint8_t     u8;
typedef uint16_t    u16;
typedef uint32_t    u32;
typedef uint64_t    u64;
typedef size_t      usize;

//typedef _Float16    f16; //only in C23
typedef float       f32;
typedef double      f64;


#endif//__HLT_MODERN_TYPES_H__
