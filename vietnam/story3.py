# Chalk & Chaos · Vietnam — Episode 3: (narration, headline, speed)
LINES = [
 ('The most important nail of this war, was found by a man, | who sat on it.', 'THE NAIL', 1.0),
 ('As the story goes, he thought it was a scorpion. But it was a nail. In a hidden door.', 'CU CHI, 1966', 1.03),
 ('And that explained everything. Because eight thousand soldiers were being shot at, by nobody. No camp. No army. Just trees. Trees that shoot back.', '8,000 VS NOBODY', 1.06),
 ('The army was under their boots. A hundred and fifty miles of tunnels. Dug by hand.', 'THE CITY BELOW', 1.0),
 ('There were kitchens down there. Hospitals. Workshops, that turned American bombs into new bombs. Even the smoke was hidden, to look like morning mist.', 'LIFE BELOW', 1.06),
 ('So the army sends in dogs. But the tunnel people wash with American soap. Now, they smell like friends. So: gas. Water. Bombs. | The tunnels are still there.', 'PLAN A: DOGS', 1.05),
 ('There is only one thing left to try. Send a man. A small one. With a pistol, a knife, and a flashlight.', 'PLAN E: YOU', 1.02),
 ("You are the tunnel rat now. It's hot. It's black. You can't stand up. | And something just moved.", 'YOUR TURN', 0.94),
 ('Is it a snake? Is it a wire? A spike? Or a person?', '', 0.95),
 ('Some men came out changed. Some never came out. And the people who lived down there? Some did not see the sun for days.', 'WHO CAME OUT?', 0.98),
 ('In the end, the bombers crushed much of Cu Chi. But it was too late. The tunnels had done their job. They led to Saigon. Part four: the night of Tet.', 'TOO LATE', 1.03),
]
END = "Follow Chalk and Chaos, so you don't miss the next part."
GAP = .2; LEAD = .22
NAME = 'vietnam-part3'; PART = 'VIETNAM · PART 3'; NEXT = ("PART 4", "THE NIGHT OF TET")
TH = [[(0, 1, 69), (1, 0.5, 67), (1.5, 1.5, 65), (3, 1, 62)], [(0, 2, 60), (2, 2, 62)], [(0, 1, 65), (1, 1, 67), (2, 1.5, 69), (3.5, 0.5, 72)], [(0, 2, 74), (2, 1, 69), (3, 1, 62)]]; KEY = -2
COVER = (3, .8, ['THE NAIL', 'IN THE DOOR'], 'VIETNAM · 1966')
NUM = (('eight thousand', '8,000'), ('A hundred and fifty', '150'))
SCORE = [('sneak', 0), ('sneak', 0), ('hunt', 0), ('dig', 0), ('dig', 0), ('sneak', 0), ('hunt', 0), ('dread', 0), ('dread', 0), ('elegy', 0), ('rise', 0), ('end', 0)]
HUD = [(3, '', 'SOLDIERS', (0, 8000, 1., '')), (3, 'No camp', 'ENEMIES FOUND', '0', '#ff6a4a'), (4, '', None), (4, 'A hundred', 'DEEP', '3 LEVELS'), (5, '', None), (6, '', 'PLAN A', 'DOGS'), (6, 'Now, they', 'PLAN A', 'FAILED', '#ff6a4a'), (6, 'gas', 'PLAN B', 'GAS'), (6, 'Water', 'PLAN C', 'WATER'), (6, 'Bombs', 'PLAN D', 'BOMBS'), (6, 'The tunnels', 'PLANS A-D', 'FAILED', '#ff6a4a'), (7, '', 'PLAN E', 'YOU', '#ff6a4a'), (8, '', 'LIGHT', '1 LAMP'), (8, "It's black", None)]
BEATS = [(1, 'sat on', 'shake'), (2, 'scorpion', 'punch'), (2, 'nail', 'punch', (540, 800)), (3, 'eight thousand', 'punch'), (3, 'shoot back', 'shake'), (4, 'under their', 'punch'), (5, 'new bombs', 'shake'), (6, 'friends', 'punch'), (6, 'gas', 'shake'), (6, 'Bombs', 'shake'), (7, 'A small one', 'punch'), (8, 'just moved', 'punch', (540, 880)), (9, 'snake', 'punch'), (9, 'wire', 'punch'), (9, 'spike', 'shake'), (9, 'person', 'shake'), (11, 'crushed', 'shake'), (11, 'too late', 'punch')]
CALM = ('H3', 'E3', 'I3', 'D5', 'NailHero')
HUSH = [(1, 'who sat', .4), (2, 'But it was', .3), (6, 'The tunnels', .45), (8, 'And something', .5), (9, 'Or a person', .25), (11, 'But it was', .3)]
