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
END = 'Follow Chalk and Chaos. The next war starts with a sound.'
GAP = .28; LEAD = .26
NAME = 'vietnam-part1'; PART = 'VIETNAM · PART 1'; NEXT = ("PART 2", "THE ATTACK THAT WASN'T")
COVER = (18, .3, ['11,000 MEN.', '56 DAYS.'], 'HOW THE VIETNAM WAR BEGAN')
SCORE = [('myst', 0), ('colony', 0), ('rise', 0), ('fort', 0), ('haul', 1.0), ('storm', .55), ('siege', 0), ('line', 0), ('watch', 0), ('end', 0)]  # (mood, seconds of silence first) per line
