import time 
from datetime import timedelta

# first = time.time()
# print(f"first time : {first}")

# local_time = time.ctime()
# print(f" Local time : {local_time}")

# print("convert time readable formated ")
# value = 52830000000  # microseconds
# m_time = timedelta(microseconds=value)
# print(f"micro second values: {m_time}")

# ot_mile_scd = 3270000000
# ot_time = timedelta(microseconds=ot_mile_scd)
# print(f"Ot_time conver to hourse : {ot_time}")

# working= 35670000000
# wor_hr = timedelta(microseconds=working)
# print(f"working hourse calculations : {wor_hr}")

class TimeConversion:

    @staticmethod
    def convert_micro_second(mssec):
        return timedelta(microseconds=mssec)
    
    @staticmethod
    def working_hrs():
        clock_in = "2026-02-20 09:30:22.000000"
        clock_out = "2026-02-20 18:30:08.000000"
        return clock_out-clock_in # return microsecond

    


if __name__ == '__main__':
    
    import time
    from datetime import datetime

    ts = int(1769754597)
    print(ts)

    print("today which date return of unixtime date of : \n",datetime.fromtimestamp(ts).date())
    print("today which day return time of unix time stam current: \n",datetime.fromtimestamp(ts).time())
    print("today which day rerutn number of unixtime current: \n",datetime.fromtimestamp(ts).isoweekday())
    print("total days of unixtime current: \n",datetime.fromtimestamp(ts).day) 
    print("unix timestap mont calculations : \n",datetime.fromtimestamp(ts).month)



    tc = TimeConversion()
    time_dict = {
        "converd_readable": 52830000000,
        "working_hourse": 35670000000,
        "ot_management": 3270000000,
        "shift working hourse": 32400000000,
        "db_working hourse": 32400000000,
        "59_minitues_calculation": 3540000000, 
    }
    

    for time_key,time_value in time_dict.items():
        m = tc.convert_micro_second(time_value)
        print(f"{time_key} =====>:  {m}")
    
    micsec = int(input("Enter the microsecond : "))
    print(f"what is time : {tc.convert_micro_second(micsec)}")
    
    
    
    # work_hourse = tc.working_hrs()
    # print(f"working hourse : {work_hourse}")
