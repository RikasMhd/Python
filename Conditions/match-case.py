def week_day(day):
    match day:
        case 1:
            return "It's Monday"
        case 2:
            return "It's Tuesday"
        case 3:
            return "It's Wednesday"       
        case 4:
            return "It's Thursday"
        case 5:
            return "It's Friday"
        case 6:
            return "It's Saturday"
        case 7:
            return "It's Sunday"
        case _:
            return "Not a Valid Day"
        
print(week_day(5))

def is_weekend(day):
    match day:
        case "saturday" | "sunday":
            return True
        case "Monday" | "Tuesday" |"Wednesday"|"Thursday"|"Friday":
            return False
        case _:
            return "Invalid Day"
print(is_weekend("saturday"))
print(is_weekend("Monday"))