# Chalk & Chaos · Vietnam — Episode 4: (narration, headline, speed)
LINES = [
 ("It's almost three in the morning, in Saigon. Nineteen men stop outside the American embassy. | In one minute, this war changes forever.", '2:47 AM', 1.0),
 ("But first, go back a few hours. It's Tet, the new year. There's a party on every street, and a ceasefire. Even the soldiers are home.", 'HOURS EARLIER', 1.06),
 ('Now look closer. Those travelers? | Not travelers. Those flowers? | Not just flowers. And those firecrackers? | Not firecrackers.', 'LOOK CLOSER', 1.03),
 ('More than a hundred cities and towns are hit, almost at once.', 'JANUARY 31, 1968', 1.06),
 ("Back at the embassy, the wall blows open. And for six hours, there is a gunfight in the ambassador's garden.", 'THE EMBASSY', 1.06),
 ('In the old city of Hue, it takes almost a month. Street by street. Wall by wall. Until most of the city is gone.', 'HUE', 1.03),
 ('But here is the strange part. The attackers lost. Badly. Tens of thousands of them were dead. They held almost nothing.', 'WHO WON?', 1.0),
 ('So why did America feel like it lost? Because for months, the generals said: we are winning. And then, this was on, during dinner.', 'AT DINNER', 1.04),
 ('The most trusted man on television, Walter Cronkite, went to see for himself. He came home with one word. | Stalemate.', 'ONE WORD', 1.0),
 ('A month later, the president quit the race. The attack had failed. | And it had worked. Part five: the war at home.', 'MARCH 31', 0.98),
]
END = "Follow Chalk and Chaos, so you don't miss the next part."
GAP = .2; LEAD = .22
NAME = 'vietnam-part4'; PART = 'VIETNAM · PART 4'; NEXT = ("PART 5", "THE WAR AT HOME")
TH = [[(0, 0.5, 69), (0.5, 0.5, 72), (1, 1, 74), (2, 1, 72), (3, 1, 69)], [(0, 1, 67), (1, 1, 69), (2, 2, 65)], [(0, 0.5, 65), (0.5, 0.5, 67), (1, 1, 69), (2, 1, 67), (3, 1, 65)], [(0, 1, 64), (1, 1, 60), (2, 2, 62)]]; KEY = 3
COVER = (10, 2.25, ['THE NIGHT', 'OF TET'], 'VIETNAM · 1968')
NUM = (('Nineteen men', '19 men'), ('More than a hundred', 'More than 100'), ('six hours', '6 hours'))
SCORE = [('dread', 0), ('feast', 0), ('feast', 0), ('panic', 0), ('panic', 0), ('hunt', 0), ('elegy', 0), ('tv', 0), ('tv', 0), ('doubt', 0), ('end', 0)]
HUD = [(1, '', 'SAIGON', '2:46 AM'), (1, 'In one', 'SAIGON', '2:47 AM', '#ff6a4a'), (2, "It's Tet", 'NEW YEAR', 'PARTY'), (3, '', 'FAKE', '0'), (3, 'Not travelers', 'FAKE', '1', '#ff6a4a'), (3, 'Not just', 'FAKE', '2', '#ff6a4a'), (3, 'Not firecrackers', 'FAKE', '3', '#ff6a4a'), (4, '', None), (5, '', 'EMBASSY', '2:47 AM'), (5, 'And for six', 'EMBASSY', '9:00 AM'), (6, '', 'HUE', 'DAY 1'), (6, 'Street', 'HUE', 'DAY 9'), (6, 'Wall', 'HUE', 'DAY 17'), (6, 'Until', 'HUE', 'DAY 26', '#ff6a4a'), (7, '', None)]
BEATS = [(1, 'Nineteen', 'punch'), (1, 'forever', 'shake'), (3, 'Not travelers', 'punch'), (3, 'Not just', 'punch'), (3, 'Not firecrackers', 'shake'), (5, 'blows open', 'shake'), (6, 'Street', 'shake'), (6, 'Wall', 'shake'), (7, 'lost', 'punch'), (8, 'we are winning', 'punch'), (9, 'Stalemate', 'slam', 'STALEMATE', 700), (10, 'quit', 'punch'), (10, 'And it had', 'punch')]
CALM = ('E4', 'F1', 'F2', 'I3', 'G3')
HUSH = [(1, 'In one', .4), (3, 'Not travelers', .3), (3, 'Not just', .3), (3, 'Not firecrackers', .35), (5, 'blows open', .5), (9, 'Stalemate', .5), (10, 'And it had', .4)]
