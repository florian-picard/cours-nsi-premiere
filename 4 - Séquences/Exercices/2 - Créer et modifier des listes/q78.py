def arrondir(n):
    """ float -> float """
    ent, frac = int(n), n - int(n)
    if frac == 0 or frac == 0.5:
        return n
    if n < ent + 0.5:
        return ent + 0.5
    else:
        return ent + 1

for n in [16.51, 15.4, 16, 16.5]:
    print(arrondir(n))
    
def arrondir_notes(notes):
    """ [float] -> None
    Arrondi les notes au demi-point supérieur """
    for i in range(len(notes)):
        notes[i] = arrondir(notes[i])
    return None

def arrondir_darren(notes):
    """ [float] -> [float]
    Arrondi les notes au demi-point supérieur """
    record = []
    for n in notes:
        r = arrondir(n)
        record.append(r)
    return record
    
# notes = [16.5, 9.9, 6.4, 7.8, 11.7, 15.4]
# notes = (16.5, 9.9, 6.4, 7.8, 11.7, 15.4)
# print(arrondir_notes(notes))
# rec = arrondir_darren(notes)
# print(rec)

notes = [16.5, 9.9, 6.4, 7.8, 11.7, 15.4]
arrondir_notes(notes)
assert notes == [16.5, 10, 6.5, 8, 12, 15.5]
