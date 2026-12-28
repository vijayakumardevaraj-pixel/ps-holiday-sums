#  Given a time in 12-hour AM/PM format, convert it to military (24-hour) time.

# Note: - 12:00:00AM on a 12-hour clock is 00:00:00 on a 24-hour clock.
# - 12:00:00PM on a 12-hour clock is 12:00:00 on a 24-hour clock.  

# s="12:01:00AM"
# Return '00:01:00'.

# answer


def timeConversion(a):
    if a[-1] =="M" and a[-2]=="P":
      b=a.split(":")
      hl= int(b[0])
      hel= 12 + hl
      c=str(hel)
      l=b.pop(-1)
      
  
      for i in range(1,len(b)):
        c=c+":"+b[i]
  # for i in range(0,2):
  #   c=c+":"+l[i]
      return(c+":"+l[0]+l[1])  
    else: 
      if a[0] == "1" and a[1] =="2":
        b=a.split(":")
        hl= int(b[0])
        hl = "00"
        c=str(hl)
        l=b.pop(-1)
    # print(l)
  
        for i in range(1,len(b)):
          c=c+":"+b[i]
  # for i in range(0,2):
  #   c=c+":"+l[i]
        return(c+":"+l[0]+l[1])
      else:
        
        b=a.split(":")
        l=b.pop(-1)
        c=b[0]
        for i in range(1,len(b)):
          c=c+":"+b[i]
        return(c+":"+l[0]+l[1])
print(timeConversion("12:45:54PM"))    