def dig_to_z(target_z):
	curr_z = get_pos_z()
	if curr_z < target_z:
		return False
		
	while curr_z > target_z:
		dig()
		curr_z = get_pos_z()
	return True

def flatten_to_z_single(target_z):
	world_size = get_world_size()
	for _ in range(world_size):
		for _ in range(world_size):
			dig_to_z(target_z)
			move(East)
		move(North)

def climb_to_z(target_z):
	curr_z = get_pos_z()
	while curr_z > target_z:
		dig()
		curr_z = get_pos_z()
		
	if curr_z < target_z:
		hover(target_z)
	return True

# def goto(x, y):
# 	while get_pos_x() < x:
# 		move(East)
# 	while get_pos_x() > x:
# 		move(West)
# 	while get_pos_y() < y:
# 		move(North)
# 	while get_pos_y() > y:
# 		move(South)

def goto(tx, ty, world_size):
	HALF = world_size // 2
	
	cx = get_pos_x()
	cy = get_pos_y()
	dx = (tx - cx) % world_size
	dy = (ty - cy) % world_size
	if dx <= HALF:
		for _ in range(dx):
			move(East)
	else:
		for _ in range(world_size - dx):
			move(West)
	if dy <= HALF:
		for _ in range(dy):
			move(North)
	else:
		for _ in range(world_size - dy):
			move(South)

def dig_to_ground_type(ground_type):
	while get_ground_type() != ground_type:
		dig()

def dig_to_ground_types(ground_types):
	while get_ground_type() not in ground_types:
		dig()

def dig_to_ground_types_limit_z(ground_types, limit_z):
	while get_ground_type() not in ground_types:
		if get_pos_z() <= limit_z:
			return True
		dig()
	
	return False
		
def flatten_col(ground_types):
	for j in range(get_world_size()):
		while get_ground_type() not in ground_types:
			dig()
		move(North)
		
def flatten_to_ground_types(ground_types):
	world_size = get_world_size()
	for i in range(world_size):
		while num_drones() >= max_drones():
			pass
		
		spawn_drone(flatten_col, ground_types)
		move(East)

def flatten_z_col(target_z):
	for j in range(get_world_size()):
		while get_pos_z() > target_z:
			dig()
		move(North)

def flatten_to_z(target_z):
	world_size = get_world_size()
	for i in range(world_size):
		while num_drones() >= max_drones():
			pass
		
		spawn_drone(flatten_z_col, target_z)
		move(East)

def single_drone_find_ground_types_scan_level(ground_types, world_size):
	curr_z = get_pos_z()
	
	for i in range(world_size):
		for j in range(world_size):
			dig_to_z(curr_z)
			if get_ground_type() in ground_types:
				return True
			else:
				dig()
			move(North)
		move(East)
	
	return False

def single_drone_find_ground_types(ground_types, world_size):
	found_ground_type = False
	while not found_ground_type:
		dig()
		found_ground_type = single_drone_find_ground_types_scan_level(ground_types, world_size)
