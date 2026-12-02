def main():
    #input time
    time = input("What time is it? ")
    #convert time
    converted_time = convert(time)
    #if conditions
    if 7.0 <= converted_time <= 8.0:
        print("Breakfast Time")
    elif 12.0 <= converted_time <= 13.0:
            print("Lunch Time")
    elif 18.0 <= converted_time <= 19.0:
            print("Dinner Time")


def convert(time):
    #split time using : and convert to float
    hours, minutes = time.split(":")
    hours = float(hours)
    minutes = float(minutes)
    #take the minutes and divide them by 60, round to 1 decimal place.
    minutes = (minutes/60)
    #add value back to hours
    converted_time = hours+minutes
    #return converted time
    return converted_time

if __name__ == "__main__":
    main()