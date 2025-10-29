## ANSWER 1
##import calendar

def print_days_in_month():
    year =int(input("enter the  year: "))
    month_input=input("enter the month(name or number").strip()
    if month_input.isdigit():
        month=int(month_input)
    else:
        try:
            month=list(calendar.month_name).index(month_input.capitalize())
        except ValueError:
            print("invalid month name!")
        return
    if 1<= 12:
        print(f"\Days in {calendar.month_name[month]}{year}")
        cal=calendar.monthcalendar(year,month)
        for week in cal:
            for day in week:
                if day !=0:
                    print(day,end="")
        print()
    else:
        print("invalid month number!")
    print_days_in_month()
