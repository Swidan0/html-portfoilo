# Chalk & Chaos · Vietnam — Episode 6: (narration, headline, speed)
LINES = [
 ('If the radio plays White Christmas, in April, | run.', 'SAIGON, 1975', 1.0),
 ("That's the secret signal. First, the weather: a hundred and five degrees, and rising. Then, the song. It means: leave. Right now.", 'THE SIGNAL', 1.05),
 ('But rockets have just hit the airport. No planes. So more than seven thousand people have to get out by helicopter. In less than a day.', 'NO PLANES', 1.07),
 ('And thousands more are pushing at the embassy gate. Many worked for the Americans. They hold up papers. They hold up children.', 'THE GATE', 1.03),
 ('All night, helicopters land on the roof. Out at sea, the ships run out of space. So, what do you do with a perfectly good helicopter? | You push it in the ocean.', 'ALL NIGHT', 1.05),
 ('Then, before dawn, a new order. | Americans only. Hundreds of people are still in the yard. They were promised a seat. They wait for the next helicopter. | It never comes.', 'NEW ORDER', 0.98),
 ("Sunrise. Eleven Marines are alone on the roof. And for a while, it looks like everyone forgot them. | Then, they hear it. They climb in. And it's gone.", 'THE LAST ELEVEN', 1.0),
 ('A few hours later, a tank crashes through the palace gate. Thirty years of war. | Over.', 'APRIL 30', 1.03),
 ('Millions of Vietnamese were dead. More than fifty eight thousand Americans. And it all began in a misty valley, with a country that wanted to be free.', '', 0.95),
]
END = 'That was Vietnam, in six parts. Follow Chalk and Chaos for the next story.'
GAP = .2; LEAD = .22
NAME = 'vietnam-part6'; PART = 'VIETNAM · PART 6'; NEXT = ("THE END", "VIETNAM, IN 6 PARTS")
TH = [[(0, 2, 69), (2, 1, 70), (3, 1, 69)], [(0, 1.5, 65), (1.5, 0.5, 67), (2, 2, 62)], [(0, 2, 72), (2, 1, 70), (3, 1, 69)], [(0, 1, 67), (1, 1, 64), (2, 2, 69)]]; KEY = -3
COVER = (24, .45, ['THE LAST', 'HELICOPTER'], 'SAIGON · 1975')
NUM = (('a hundred and five', '105'), ('seven thousand', '7,000'), ('Eleven Marines', '11 Marines'), ('Thirty years', '30 years'), ('fifty eight thousand', '58,000'))
SCORE = [('radio', 0), ('radio', 0), ('chase', 0), ('gate', 0), ('gate', 0), ('dread', 0), ('hush', 0), ('gate', 0), ('elegy', 0), ('end', 0)]
HUD = [(3, '', 'APRIL 29', 'MORNING'), (4, '', 'APRIL 29', '5:00 PM'), (5, '', 'APRIL 30', '1:00 AM'), (5, 'Out at sea', 'APRIL 29', 'ALL DAY'), (6, '', 'APRIL 30', '3:45 AM', '#ff6a4a'), (7, '', 'APRIL 30', '7:50 AM'), (8, '', 'APRIL 30', 'LATE MORNING'), (9, '', None)]
BEATS = [(1, 'run', 'shake'), (2, 'and rising', 'punch'), (2, 'Right now', 'punch', (540, 760)), (3, 'rockets', 'shake'), (3, 'airport', 'shake'), (3, 'seven thousand', 'punch'), (4, 'pushing', 'shake'), (4, 'children', 'punch', (540, 800)), (5, 'ocean', 'shake'), (6, 'Americans only', 'shake'), (6, 'It never', 'punch', (540, 700)), (7, 'Eleven', 'punch'), (7, 'they hear', 'punch', (640, 760)), (8, 'crashes', 'shake'), (8, 'Over', 'slam', 'OVER.')]
CALM = ('F3', 'Never', 'G3', 'I1', 'I2', 'I3')
HUSH = [(1, 'run', .55), (5, 'You push', .4), (6, 'Americans only', .45), (6, 'It never', 1.4), (7, 'Then, they', .9), (8, 'crashes', .5), (8, 'Over', .45)]
