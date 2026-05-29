def format_pace(time, distance):

    pace = time / distance

    minutes = int(pace)
    seconds = int((pace - minutes) * 60)

    return f"{minutes}:{seconds:02d}"