def read_then_close(reader):
    try:
        value = reader.read()
    except BaseException:
        try:
            reader.close()
        except BaseException:
            pass
        raise
    reader.close()
    return value


# Essential verification cases:
# - read returns a value, None, or an empty value: returned unchanged;
#   read called once and close called once.
# - read raises a BaseException: close called once and the identical
#   exception object is re-raised.
# - read raises and close also raises: the identical read exception wins.
# - read succeeds and close raises: the close exception propagates.
