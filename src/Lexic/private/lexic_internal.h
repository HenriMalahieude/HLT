#ifndef __HEPH_INTERNAL_PRIVATE_LEXIC__
#define __HEPH_INTERNAL_PRIVATE_LEXIC__

#include "../lexic.h"

//Helpers
#include "modern_types.h"
#include "string/handy.h"
#include "log/warn.h"

extern i32 regex_line_no, regex_colu_no;

/*Definition of a Token*/
struct lxc_definition {
    char *name;
    char *regex;
};

/*Entire Vocabulary Rules*/
struct lxc_vocabulary {
    struct lxc_definition *definitions;
    i32 def_count;
};

bool RegexValidate(char *reg);

bool RegexMatch(char *reg, char *input);

#endif
