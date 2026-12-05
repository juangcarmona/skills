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
