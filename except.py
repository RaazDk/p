def set_temp (arg):
    if arg >300:
        raise ValueError("this is too high.. ")

set_temp(400)