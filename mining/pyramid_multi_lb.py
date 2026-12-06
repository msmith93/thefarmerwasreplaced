from mining_utils import *

world_size = get_world_size()

if False:
	world_size = 6
	set_world_size(world_size)
	jump(Unlocks.Pyramid)

def determine_pyramid_size(world_size):
	# Returns size of pyramid
	# Ends with drone on bottom left of pyramid
	
	# Sand/Limestone found, dig to base
	while get_ground_type() != Grounds.Limestone:
		dig()
	
	limestone_z = get_pos_z()
	
	hit_limit = False
	while not hit_limit:
		move(West)
		hit_limit = dig_to_ground_types_limit_z({Grounds.Limestone, Grounds.Sand}, limestone_z)
	
	move(East)
	
	left_edge = get_pos_x()
	
	ret_y = get_pos_y()
	
	hit_limit = False
	while not hit_limit:
		move(North)
		hit_limit = dig_to_ground_types_limit_z({Grounds.Limestone, Grounds.Sand}, limestone_z)
	
	move(South)
	top_edge = get_pos_y()
	
	goto(get_pos_x(), ret_y)
	
	hit_limit = False
	while not hit_limit:
		move(South)
		hit_limit = dig_to_ground_types_limit_z({Grounds.Limestone, Grounds.Sand}, limestone_z)
		
	move(North)
	bottom_edge = get_pos_y()
	
	pyramid_size = top_edge - bottom_edge + 1
	
	return pyramid_size, limestone_z

def ensure_sand_height_tile(sand_height_z):
	dig_to_ground_types({Grounds.Limestone, Grounds.Sand})
	curr_z = get_pos_z()
	sands_needed = sand_height_z - curr_z
	for _ in range(sands_needed):
		if get_entity_type() != Entities.Sunflower:
			place(Grounds.Sand)

def ensure_sand_height_column(kwargs):
	layer_size, sand_height_z = kwargs
	for j in range(layer_size):
		ensure_sand_height_tile(sand_height_z)
		move(North)

def ensure_sand_height_layer(layer_size, sand_height_z):
	# assume drone is on bottom left of pyramid (at curre pyramid size)
	
	x_prev = get_pos_x()
	y_prev = get_pos_y()
	for i in range(layer_size):
		while num_drones() >= max_drones():
			pass
			
		spawn_drone(ensure_sand_height_column, (layer_size, sand_height_z))
		
		move(East)
		goto(get_pos_x(), y_prev)
	goto(x_prev + 1, y_prev + 1)
	
	return False

def rebuild_pyramid(pyramid_size, limestone_z):
	# assume drone is on bottom left of pyramid
	left_edge_x = get_pos_x()
	left_edge_y = get_pos_y()
	
	finished = False
	for i in range(pyramid_size // 2):
		finished = ensure_sand_height_layer(pyramid_size - (i * 2), limestone_z + i + 1)
		if finished:
			break

	if finished:
		goto(left_edge_x + pyramid_size // 2, left_edge_y + pyramid_size // 2)
	else:
		ensure_sand_height_tile(limestone_z + (pyramid_size // 2) + 1)

def find_and_build_pyramid(world_size):
	single_drone_find_ground_types({Grounds.Limestone, Grounds.Sand}, world_size)
	pyramid_size, limestone_z = determine_pyramid_size(world_size)
	rebuild_pyramid(pyramid_size, limestone_z)


while num_items(Items.Power) < 150000:
	find_and_build_pyramid(world_size)

	harvest()
	for i in range(15):
		dig()