def try_parse(s):
    s = s.strip()
    if s == "":
        return None
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return s

#print(try_parse("a"))
