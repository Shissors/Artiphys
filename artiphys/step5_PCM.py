import pyglet
from pyglet import shapes
from Artiphys import PolymerChainModel

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
MONOMER_RADIUS = 5

class PolymerScene(pyglet.window.Window):
    def __init__(self):
        super().__init__(width=WINDOW_WIDTH, height=WINDOW_HEIGHT, caption='Polymer Chain Dynamics')

        self.model= PolymerChainModel(num_monomers=3, stiffness=1000.0, damping=1.0, length=50.0)

        self.monomers=[]
        self.bonds=[]

        for i in range (self.model.num):
            color = (255, 0, 0) if i == 0 else (0, 0, 255)
            monomer_view =shapes.Circle(0,0, MONOMER_RADIUS, color=color)
            self.monomers.append(monomer_view)

            if i <self.model.num - 1 :
                bond_view =shapes.Line(0, 0, 0, 0, width=2, color=(200, 200, 200))
                self.bonds.append(bond_view)
        
        pyglet.clock.schedule_interval(self.update, 1/60.0)

    def update(self, dt):
        self.model.update(dt)

        for i in range(self.model.num):
            x, y = self.model.positions[i]
            self.monomers[i].x = x
            self.monomers[i].y = y

            if i < self.model.num - 1:
                x_next, y_next = self.model.positions[i+1]
                self.bonds[i].x = x
                self.bonds[i].y = y
                self.bonds[i].x2 = x_next
                self.bonds[i].y2 = y_next

    def on_draw(self):
        self.clear()
        for bond in self.bonds:
            bond.draw()
        for monomer in self.monomers:
            monomer.draw()

if __name__=="__main__":
    window =PolymerScene()
    pyglet.app.run()

        