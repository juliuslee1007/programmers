def str_over_write(my_string, overwrite_string, s):
    return (my_string[:s] + overwrite_string + my_string[s + len(overwrite_string):])