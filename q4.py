def convert_minutes(numberofepisodes, durationperepisode):
    total_minutes = numberofepisodes * durationperepisode
    hours = total_minutes // 60
    remaining_minutes = total_minutes % 60
    return (hours, remaining_minutes)
numberofepisodes = 10
durationperepisode = 45
hours, remaining_minutes = convert_minutes(numberofepisodes, durationperepisode)
print(f"Total time to watch the series: {hours} hours and {remaining_minutes} minutes")