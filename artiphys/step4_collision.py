import pyglet 
from pyglet import shapes
from artiphys.Artiphys import CollisionModel , ParticleModel
import random

class CollisionScene(pyglet.window.Window):
    def __init__(self):
        super().__init__(width=800, height=600, caption="test")
        self.model_manager = CollisionModel(800,600)
        self.particle_views=[]

        for i in range(6):
            r= 20 + random.uniform(-5,5)
            m=r*0.5

            p_model= ParticleModel(x=random.uniform(r, 800-r),
                                   y=random.uniform(r, 600-r),
                                   vx=random.uniform(-100,100),
                                   vy=random.uniform(-100, 100),
                                   radius=r,
                                   mass=m)
            self.model_manager.add_particle(p_model)

            p_view= shapes.Circle(x=p_model.x, y=p_model.y, radius=r, color=(random.randint(0,255),random.randint(0, 255), random.randint(0, 255)))
            self.particle_views.append(p_view)
        pyglet.clock.schedule_interval(self.update, 1/60.0)

    def update(self,dt):
        self.model_manager.update(dt)

        for p_model, p_view in zip (self.model_manager.particles, self.particle_views):
            p_view.x = p_model.x
            p_view.y =p_model.y

    def on_draw(self):
        self.clear()
        for p_view in self.particle_views:
            p_view.draw()

if __name__=="__main__":
    window= CollisionScene()
    pyglet.app.run()