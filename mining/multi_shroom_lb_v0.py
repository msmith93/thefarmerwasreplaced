clear()
from mining_utils import dig_to_ground_type, goto, flatten_to_ground_types

world_size = get_world_size()

# Process a row of mushrooms
	
def shroom_col():
	dig()
	target_shroom_num = measure()
	target_shroom_y = get_pos_y()
	target_shroom_z = get_pos_z()
	for i in range(world_size):
		move(North)
		curr_shroom_num = measure()
		if curr_shroom_num == target_shroom_num:
			for j in range(get_pos_y() - target_shroom_y):
				push(South)
				move(South)
		elif get_pos_z() > target_shroom_z:
			dig()
	
def hanlde_shroom():
	while num_drones() >= max_drones():
		pass
	
	spawn_drone(shroom_col)
	
	move(East)
	
def multi_mushroom():
	
	for i in range(world_size):
		for j in range(world_size):
			dig_to_ground_type(Grounds.Mushroom)
			move(East)
		move(South)
	goto(0,0)

	while get_ground_type() == Grounds.Mushroom:
		hanlde_shroom()
		


def multi_shroom():
	dig_to_ground_type(Grounds.Mushroom)
	
	flatten_to_ground_types({Grounds.Mushroom})
	
	goto(0,0)
	while get_ground_type() == Grounds.Mushroom:
		hanlde_shroom()
		
while num_items(Items.Mushroom) < 240000:
	multi_shroom()
	
