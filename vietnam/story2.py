# Chalk & Chaos · Vietnam — Episode 2: (narration, headline, speed)
LINES = [
 ('This sonar man is about to start a war. Because of a sound. | That might be nothing.', 'THE SOUND', 1.0),
 ('Rewind, two days. August second, nineteen sixty four. The destroyer Maddox sails off North Vietnam, when three torpedo boats come racing straight at her.', '2 DAYS EARLIER', 1.06),
 ('The Maddox opens fire. The boats turn back. And the damage to the ship? | One bullet hole. One.', 'AUGUST 2', 1.03),
 ('But now, everybody is nervous. Two nights later. Storm. No moon. And the sonar man shouts: torpedoes! Then another one. And another. More than twenty.', 'AUGUST 4', 1.07),
 ('So two warships fire into the dark, for hours. Planes fly in to help. And the pilots see, | nothing. No boats. Just black water.', 'FIRE!', 1.04),
 ('Now the captain gets a bad feeling. He cables Washington. It says, basically: bad weather, nervous sonar men, please wait.', 'THE DOUBT', 1.02),
 ('Washington does not wait. That night, the president is on television. And the jets are already on their way.', '11:36 PM', 1.05),
 ('Three days later, Congress hands him a blank check for war. The House: four hundred sixteen, to zero. The Senate: eighty eight, to two.', 'THE BLANK CHECK', 1.05),
 ('And that check gets used. First, the Marines land. Then more. Then half a million Americans.', 'HALF A MILLION', 1.03),
 ("So, what about those twenty torpedoes? Decades later, the government's own secret study came out. There was no attack. | But there was a war. Part three: the enemy under the ground.", 'THE ANSWER', 0.98),
]
END = 'Follow Chalk and Chaos. You do not want to step on this one.'
GAP = .2; LEAD = .22
NAME = 'vietnam-part2'; PART = 'VIETNAM · PART 2'; NEXT = ("PART 3", "THE ENEMY UNDERGROUND")
TH = [[(0, 1, 62), (1, 1, 65), (2, 2, 69)], [(0, 1.5, 70), (1.5, 0.5, 69), (2, 2, 65)], [(0, 1, 67), (1, 1, 65), (2, 1, 64), (3, 1, 60)], [(0, 3, 62), (3, 1, 57)]]; KEY = 0
COVER = (2, .9, ['THE ATTACK', "THAT WASN'T"], 'VIETNAM · 1964')
NUM = (('August second, nineteen sixty four', 'August 2, 1964'), ('four hundred sixteen', '416'), ('eighty eight', '88'), ('to zero', 'to 0'), ('to two', 'to 2'), ('than twenty', 'than 20'), ('those twenty', 'those 20'))
SCORE = [('dread', 0), ('chase', 0), ('chase', 0), ('panic', 0), ('panic', 0), ('doubt', 0), ('march', 0), ('march', 0), ('rise', 0), ('elegy', 0), ('end', 0)]
HUD = [(3, '', 'BULLET HOLES', (0, 1, .1, '')), (4, '', 'TORPEDOES', '0'), (4, 'torpedoes', 'TORPEDOES', '1', '#ff6a4a'), (4, 'Then another', 'TORPEDOES', (2, 22, 2.2, ''), '#ff6a4a'), (5, 'And the pilots', 'BOATS SEEN', '0'), (6, '', None), (9, '', 'U.S. TROOPS', (23000, 184000, 2.2, '')), (9, 'Then more', 'U.S. TROOPS', (184000, 536000, 2.4, ''), '#ff6a4a'), (10, '', 'TORPEDOES', '22?'), (10, 'There was no', 'TORPEDOES', '0', '#ff6a4a'), (10, 'But there was', None)]
BEATS = [(1, 'start a war', 'punch', (540, 760)), (2, 'racing', 'shake'), (3, 'opens fire', 'shake'), (3, 'One. ' if 0 else 'One bullet', 'punch', (500, 860)), (4, 'torpedoes', 'slam', 'TORPEDO!', 420), (4, 'More than', 'punch'), (5, 'fire into', 'shake'), (5, 'nothing', 'punch', (540, 760)), (6, 'please wait', 'punch'), (7, 'does not', 'punch'), (8, 'a blank check', 'punch'), (8, 'to zero', 'shake'), (9, 'half a million', 'punch'), (10, 'There was no', 'shake')]
CALM = ('A1', 'D3', 'I3', 'War')
HUSH = [(1, 'Because', .35), (3, 'One bullet', .5), (4, 'torpedoes', .3), (5, 'nothing', .5), (10, 'There was no', .5), (10, 'But there was', .45)]
