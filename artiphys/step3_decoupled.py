import pyglet
from pyglet import shapes
from artiphys.artiphys import ParticleModel

class DecoupledScene(pyglet.window.Window):
    def __init__(self):
        super().__init__(width=800, height=600, caption="Decoupled Scene")

        self.particle_model=ParticleModel(x=50, y=500, vx=150.0, vy=0)

        self.moving_dot_view=shapes.Circle(x=self.particle_model.x, y=self.particle_model.y, radius=20, color=(0,100,255))

        pyglet.clock.schedule_interval(self.update, 1/60)
    
    def update(self, dt):
        self.particle_model.update(dt, self.width, self.height)
        self.moving_dot_view.x=self.particle_model.x
        self.moving_dot_view.y=self.particle_model.y

    def on_draw(self):
        self.clear()
        self.moving_dot_view.draw()

if __name__=="__main__":
    window= DecoupledScene()
    pyglet.app.run()