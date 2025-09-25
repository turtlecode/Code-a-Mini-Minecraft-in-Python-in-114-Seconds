
from ursina import *


from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()
player = FirstPersonController()
Sky()

for z in range(10):
    for x in range(10):
        Entity(model='cube', texture='grass.png', position=(x,0,z), 
               collider='box')

def input(key):
    if key == 'left mouse down' and mouse.hovered_entity:
        pos = mouse.hovered_entity.position + mouse.normal
        Entity(model='cube', texture='grass.png', position=pos, collider='box')
    if key == 'right mouse down' and mouse.hovered_entity:
        destroy(mouse.hovered_entity)

app.run()
