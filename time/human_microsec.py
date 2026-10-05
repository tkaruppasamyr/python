from datetime import timedelta

def human_microsecond(timein):
    hrs,min = map(int, timein.split(":"))
    td = timedelta(hours=hrs,minutes=min)
    print(f"what is td : {td}")
    total_second = int(td.total_seconds()*1000000)
    return total_second

if __name__ =='__main__':
    time_input = input("Enter time (HH:MM) : ")

    micro_s = human_microsecond(time_input)
    print(f"total second : {micro_s}")
