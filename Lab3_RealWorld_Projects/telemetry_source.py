LAST_NAME = "Quinsayas"
STUDENT_ID = "TUPM-26-1928"
FAVORITE_ARTIST = "Brent Faiyaz"
SEED_NUM = int(STUDENT_ID[-1])
STREAM_LENGTH = 20 + SEED_NUM

def telemetry_stream(count=STREAM_LENGTH):
    letters = FAVORITE_ARTIST.replace(" ", "")
    value = sum(ord(c) for c in LAST_NAME) * SEED_NUM
    for i in range(count):
        value = (value * 31 + SEED_NUM + ord(letters[i % len(letters)])) % 200
        yield "ERR" if i % 7 == 6 else value