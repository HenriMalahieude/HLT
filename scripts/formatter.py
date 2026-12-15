#!/usr/bin/python3
import argparse

#################### Helper Functions ####################

#TODO: Preprocess the file to remove all new lines and extra tabs/whitespace
def preprocess_file(file):
    pass

#################### Formatting Functions ####################

#################### Whitespace covering

#TODO:  1-Line Ifs, Fors, etc
#       80-char column limit
def density_fmt(file):
    pass

#TODO: 4-spaces instead of tabs
def whitespace_chk(file):
    pass

#################### Program/Semantic covering

#TODO: Format variables as lower_snake_case in all cases
def variable_fmt(ppf):
    pass

#TODO:  UpperCamelCase public, lowerCamelCase private
#       700 line max
def function_fmt(ppf):
    pass

#TODO: CAPS_SNAKE case
def macro_fmt(ppf):
    pass

#TODO: forbid 'typedef'
def forbidden_chk(ppf):
    pass

if __name__ == "__main__":
    argp = argparse.ArgumentParser()
    argp.add_argument("--edit", action="store_true",
        help="If a violation is detected and automatic change is possible, it will go ahead and do so.")
    argp.add_argument("--no-variable", action="store_true",
        help="Do not cover variable formatting")
    argp.add_argument("--no-function", action="store_true",
        help="Do not cover function formatting")
    argp.add_argument("--no-macro", action="store_true",
        help="Do not cover macro formatting")
    argp.add_argument("--no-forbid", action="store_true",
        help="Do not cover forbidden keyword notification")
    argp.add_argument("--no-whitespace", action="store_true",
        help="Do not cover whitespace checking")
    argp.add_argument("--no-density", action="store_true",
        help="Do not cover density checking")

    args = argp.parse_args()

    print("TODO")
