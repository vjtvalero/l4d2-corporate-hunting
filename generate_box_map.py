"""
Generates a sealed box room VMF for Left 4 Dead 2.

Interior dimensions : 512 x 512 x 256 units
Wall thickness      : 32 units (all 6 brushes)
Texture             : DEV/DEV_MEASUREGENERIC01
"""

from vmflib import vmf
from vmflib.tools import Block
from vmflib.types import Vertex

# ---------------------------------------------------------------------------
# Map initialization
# ---------------------------------------------------------------------------
m = vmf.ValveMap()

TEXTURE = 'DEV/DEV_MEASUREGENERIC01'

# ---------------------------------------------------------------------------
# Room geometry
# ---------------------------------------------------------------------------
# Interior void : X(-256 .. +256), Y(-256 .. +256), Z(0 .. 256)
# Wall thickness: 32 units each side
# Outer shell   : X(-288 .. +288), Y(-288 .. +288), Z(-32 .. 288)
#
# Layout strategy to ensure a fully sealed room with no gaps or overlaps:
#   - Floor and ceiling span the full outer footprint (576 x 576).
#   - North/South walls span the full outer X width (576) and the inner Z height (256).
#   - East/West  walls span the inner Y width     (512) and the inner Z height (256).
#   The N/S walls cover the four vertical corner columns that E/W walls would miss.

# Floor  — Z(-32 .. 0),   full outer footprint
floor = Block(Vertex(0, 0, -16), (576, 576, 32), TEXTURE)
m.world.children.append(floor)

# Ceiling — Z(256 .. 288), full outer footprint
ceiling = Block(Vertex(0, 0, 272), (576, 576, 32), TEXTURE)
m.world.children.append(ceiling)

# North wall (y+) — Y(256 .. 288), full outer X width, inner height
north = Block(Vertex(0, 272, 128), (576, 32, 256), TEXTURE)
m.world.children.append(north)

# South wall (y-) — Y(-288 .. -256), full outer X width, inner height
south = Block(Vertex(0, -272, 128), (576, 32, 256), TEXTURE)
m.world.children.append(south)

# East wall (x+) — X(256 .. 288), inner Y width, inner height
east = Block(Vertex(272, 0, 128), (32, 512, 256), TEXTURE)
m.world.children.append(east)

# West wall (x-) — X(-288 .. -256), inner Y width, inner height
west = Block(Vertex(-272, 0, 128), (32, 512, 256), TEXTURE)
m.world.children.append(west)

# ---------------------------------------------------------------------------
# Entities
# ---------------------------------------------------------------------------

# Omni light at room centre, half height (128 units).
# _light format: R G B Intensity  (0-255 each)
light = vmf.Entity('light')
light.origin = '0 0 128'
light.properties['_light'] = '255 255 255 200'

# Primary player spawn at floor centre (feet at z=0).
player_start = vmf.Entity('info_player_start')
player_start.origin = '0 0 0'

# L4D2 survivor spawn position — same location as player start.
survivor_pos = vmf.Entity('info_survivor_position')
survivor_pos.origin = '0 0 0'

# ---------------------------------------------------------------------------
# Write output
# ---------------------------------------------------------------------------
m.write_vmf('box_map.vmf')
print('Generated box_map.vmf')
