english = {'aryo', 'rifki', 'dwi', 'putra', 'pratama'}

korean = {'aryo', 'un', 'jong', 'kim'}

one_lenguage = english ^ korean
print(one_lenguage)

one_lenguage = english.union(korean) - english.intersection(korean)

