

year=2026

def is_leap_year(year:int)->bool:
    if not isinstance(year,int):
      raise TypeError("this is not a int Type")
    if year < 1582:
       raise ValueError("enter a valid year")
    if year % 4==0 and year %100 !=0 or year %400==0:
       return True
    else:
       return False
if __name__=="__main__":
      
      try:
          is_leap_year(year)
      except (TypeError,ValueError)as e:
          print("error", e)
      except Exception as e:
          print("error",e)

print(is_leap_year(year))