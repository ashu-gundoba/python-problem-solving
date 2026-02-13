def partySuccessPartyCheck(day,attendees):
    day=["SUN","MON","TUE","WED","THU","FRI","SAT"]

    if day not in day or attendees<0:
        return "invalid input"
    if day in["FRI","SAT","SUN"]:
        if attendees>=1500:
            return"successfull"
        else:
            return"unsuccessful"
    else:
        if 700<=attendees<=1000:
             return"successfull"
        else:
            return"unsuccessful"
    

day = input("enter the day:").strip().upper()
attendees=int(input("Enter the number of attendees").strip())
print(partySuccessPartyCheck(day,attendees))