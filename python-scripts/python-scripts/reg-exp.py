import re

r=re.search('[7-9]\d{9}', "My mobile is 9876544444. My eid is 223")

print r.group()
print r.start()
print r.end()
print r.span()


r=re.findall('\d+','13 blue pens, 9 balls, 6 books and 20 rupees')

print r

r=re.spilt('[,:-]',"Ramesh,223-sjhfd@yahoo.com:Trainer")

print r
