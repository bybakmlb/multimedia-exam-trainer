import wave, struct, math

RATE = 44100                 # отсчётов в секунду
NOTES = {"C": 261.63, "D": 293.66, "E": 329.63, "F": 349.23, "G": 392.00}
MELODY = [("E", .3), ("E", .3), ("F", .3), ("G", .3), ("G", .3), ("F", .3),
          ("E", .3), ("D", .3), ("C", .3), ("C", .3), ("D", .3), ("E", .3), ("E", .6)]

# огибающая: быстрый подъём, затем плавное затухание к нулю
def envelope(t, length):
    attack = 0.02
    if t < attack:
        return t / attack
    return 1 - (t - attack) / (length - attack)

def make_note(freq, length):
    out = []
    for i in range(int(RATE * length)):
        t = i / RATE
        out.append(0.5 * envelope(t, length) * math.sin(2 * math.pi * freq * t))
    return out

# эхо: к звуку прибавляем его же, но раньше на delay секунд и тише
def add_echo(samples, delay, decay):
    shift = int(RATE * delay)
    out = samples + [0.0] * (shift * 4)       # место для хвоста
    for i in range(shift, len(out)):
        out[i] += decay * out[i - shift]
    return out

def save(name, samples):
    peak = max(1.0, max(abs(s) for s in samples))    # чтобы не было перегруза
    with wave.open(name, "wb") as f:
        f.setnchannels(1)        # моно
        f.setsampwidth(2)        # 2 байта = 16 бит
        f.setframerate(RATE)
        f.writeframes(b"".join(struct.pack("<h", int(s / peak * 32767)) for s in samples))

melody = []
for note, length in MELODY:
    melody += make_note(NOTES[note], length)

save("melody.wav", melody)
save("melody_echo.wav", add_echo(melody, delay=0.25, decay=0.4))
print("Готово, длительность", round(len(melody) / RATE, 1), "с")
