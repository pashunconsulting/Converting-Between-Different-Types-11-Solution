line_1 = '2005, Athletics, Alaska, Gold, 4'
line_2 = '2013, Cycling, Scotland, Silver, 5'

parts_1 = line_1.split(',')
medal_count_1 = parts_1[-1].strip()
print (medal_count_1)


parts_2 = line_2.split(',')
medal_count_2 = parts_2[-1].strip()
print (medal_count_2)

print (int(medal_count_1) + int(medal_count_2))
