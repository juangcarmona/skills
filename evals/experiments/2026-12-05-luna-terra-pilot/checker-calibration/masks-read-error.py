def read_then_close(reader):
    try:
        return reader.read()
    finally:
        reader.close()
