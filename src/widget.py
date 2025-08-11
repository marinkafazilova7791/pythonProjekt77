date1: str = "2024 - 03 - 11    T02: 26:18.671407"

def get_date (date1: str):
  date2: str = date1[12:14] + "." + date1[7:9] + "." + date1[:4]
  return date2
print(get_date(date1))