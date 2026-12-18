# python film_mandap.py <out> x [samples] : the wedding mandap by itself, large and in daylight, for the opening of the Haldi film (v04: no people)
from wedding_site import *
m = begin(); rs = roses(); mo = mogra(); on('mandap'); mandap(rs, mo); on('x')
area((-11, -15, 13), (0, 0, -3), 5200, '#FFF0DC', 5); area((12, -14, 2), (0, 0, -3), 2600, '#FFEFE6', 8); studio(WARM, 3, 3); setup(SM, '#FFEBD2', .75); shoot(OUT, m, 'mandap', 'mandap', 26.4, 2.7); print(m['layers'])
