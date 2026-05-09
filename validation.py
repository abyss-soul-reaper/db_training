import re

BIRTH_PATTERN = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$")
SEX_PATTERN = re.compile(r"^[FM]$")

# =====     GENERIC VALIDATION FUCNTION DEPENDING ON VALUE/TYPE      =====
def validate_name(value):
    if not value.isascii():
        return False
    return True
    
def validate_number(value):
    if not value.isdigit():
        return False
    return True
    
def validate_date(value):
    if not re.fullmatch(BIRTH_PATTERN, value):
        return False
    return True
    
def validate_sex(value):
    if not re.fullmatch(SEX_PATTERN, value):
        return False
    return True
    

