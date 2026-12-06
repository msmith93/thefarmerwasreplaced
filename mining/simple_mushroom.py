from mining_utils import dig_to_ground_type

clear()
jump(Unlocks.Mushrooms)
world_size = get_world_size()

for col in range(world_size):
	for row in range(world_size):
		dig_to_ground_type(Grounds.Mushroom)
		if col % 2 == row % 2:
			dig()
		move(North)
	move(East)

dirs = [North, East, South, West]

def check_adjacent_mushrooms():
	global dirs

	mush_type = measure()

	for dir in dirs:
		if measure(dir) == mush_type:
			push(dir)
			return True
	
	return False

for col in range(world_size):
	for row in range(world_size):
		dig_to_ground_type(Grounds.Mushroom)
		if col % 2 != row % 2:
			check_adjacent_mushrooms()
		move(North)
	move(East)
