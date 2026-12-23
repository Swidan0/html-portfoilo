# Chalk & Chaos · Vietnam — Episode 1: (id, narration, headline)
LINES = [
 ("May, nineteen fifty four. In a misty valley called Dien Bien Phu, an empire is about to lose everything.", "DIEN BIEN PHU"),
 ("For generations, France had ruled Vietnam. Rice, rubber, coal. The land was rich. The people working it were not.", "THE COLONY"),
 ("In nineteen forty five, Ho Chi Minh declared independence. France said no. And a long war began.", "INDEPENDENCE"),
 ("Then France built a fortress in this valley. Almost eleven thousand men, ringed by mountains. They believed nobody could ever get big guns up there.", "THE FORTRESS"),
 ("They were wrong. Thousands of people dragged the cannons up by hand. Through jungle. At night. Inch by inch.", "BY HAND"),
 ("On March thirteenth, the mountains opened fire. The runway was finished in a day. The fortress was cut off.", "MARCH 13"),
 ("Fifty six days of rain, mud, and trenches creeping closer. On May seventh, the fortress fell.", ""),
 ("In Geneva, a line was drawn across Vietnam. North, and South. Elections were supposed to reunite it in two years.", "GENEVA, 1954"),
 ("Those elections never came. And across the ocean, America was watching. Part two: the attack that wasn't.", "NO ELECTION"),
]
END = "Follow Chalk and Chaos, so you don't miss the next part."
NAME = 'vietnam-part1'; PART = 'VIETNAM · PART 1'; NEXT = ("PART 2", "THE ATTACK THAT WASN'T")
COVER = (14, .3, ['11,000 MEN.', '56 DAYS.'], 'HOW THE VIETNAM WAR BEGAN')
CUES = {1: [('wind', 0, 0)], 4: [('wind', 0, 0)], 5: [('night', 0, 0)], 6: [('boom', x, .6) for x in (.55, 1.65, 2.75, 3.6, 3.85, 4.1, 4.35, 4.8, 5.2, 5.7, 6.2)], 7: [('rain', 0, .66)], 8: [('stamp', 4.7, .9)], 9: [('sea', 0, 0)]}
