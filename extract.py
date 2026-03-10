from datetime import datetime

#create DateTime object
dt=datetime(1997,9,14)

#extract date
extract_date=lambda x: (x.year,x.month,x.day)
print(extract_date(dt))
