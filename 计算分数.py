s1 = int(input('first grade'))
s2 = int(input('second grade'))
if s1<s2:
    print('your grade increases %.1f %%' % ((s2-s1)*100/s1))
elif s1>s2:
    print('your grade decreases %.1f %%' % ((s1-s2)*100/s1))
else:
    print('no difference')