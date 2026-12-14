
from mining_utils import dig_to_ground_type, goto, dig_to_z

# clear()
# jump(Unlocks.Mushrooms)
# set_execution_speed(5)
world_size = get_world_size()

ALL_BLOCKS = [Grounds.Block_Blue, Grounds.Block_Red, Grounds.Block_Green]

def track_mushroom(mushroom_mapping):

	if not get_ground_type() == Grounds.Mushroom:
		return

	curr_shroom = measure()
	curr_x = get_pos_x()
	if curr_shroom not in mushroom_mapping:
		mushroom_mapping[curr_shroom] = [curr_x]
	else:
		mushroom_mapping[curr_shroom].append(curr_x)

def combine_shrooms(curr_x, matching_shroom_x):
	# Assumption matching shroom is West of current x
	# Assumption: all z levels in between curr x and matching shroom x are 1 below curr_x's z value

	num_pushes_needed = curr_x - matching_shroom_x
	if num_pushes_needed > 5:
		dig()
		return

	for _ in range(num_pushes_needed):
		push(West)
		move(West)

	# Mushrooms are combined
	place(ALL_BLOCKS[random() * 3 // 1])

	for _ in range(num_pushes_needed):
		move(East)

def handle_mushroom_row(flatten_needed, target_z):
	mushroom_mapping = {}
	
	for col in range(world_size):
		if flatten_needed:
			dig_to_z(target_z)
		# Check if new mushroom encountered is already tracked in row
		curr_shroom = measure()
		if curr_shroom in mushroom_mapping and mushroom_mapping[curr_shroom]:
			# Assumption is that most recently appended shroom in the tracking list is closest to drone's current position
			closest_matching_shroom_x = mushroom_mapping[curr_shroom].pop()
			combine_shrooms(get_pos_x(), closest_matching_shroom_x)
		else: # no match for this mushroom
			dig()
			if not get_ground_type() in {Grounds.Mushroom, Grounds.Block_Blue, Grounds.Block_Red, Grounds.Block_Green} or num_items(Items.Mushroom) >= 240000:
				return True

		track_mushroom(mushroom_mapping)
		move(East)

	return False

def handle_mushroom_layer(mushroom_z):
	drone_ids = []

	for row in range(world_size):
		while num_drones() >= max_drones():
			pass
		drone_ids.append(spawn_drone(handle_mushroom_row, True, mushroom_z))
		move(North)

	while True:
		for drone_id in drone_ids:
			if has_finished(drone_id):
				finished_mushrooms = wait_for(drone_id)
				if finished_mushrooms:
					return

		while num_drones() >= max_drones():
			pass
		drone_ids.append(spawn_drone(handle_mushroom_row, False, mushroom_z))
			
		move(North)


def multi_dig_to_ground_type(ground_type):
	while get_ground_type() != ground_type:
		while num_drones() >= max_drones():
			pass
		
		spawn_drone(dig_to_ground_type, ground_type)


while num_items(Items.Mushroom) < 240000:
	multi_dig_to_ground_type(Grounds.Mushroom)
	#dig_to_ground_type(Grounds.Mushroom)
	mushroom_z = get_pos_z()
	
	goto(0, 0, world_size)
	handle_mushroom_layer(mushroom_z)

	
