import pyglet
from pyglet import shapes

class MovingScene(pyglet.window.Window):
    def __init__(self):
        super().__init__(width=500, height=600, caption="Dynamic Scene")
        self.moving_dot=shapes.Circle(x=50, y=300, radius=20, color=(0,100,255))
        self.velocity=150

        pyglet.clock.schedule_interval(self.update, 1/60)
    
    def update(self,dt):
        distance=self.velocity *dt
        self.moving_dot.x += distance

        if self.moving_dot.x> self.width:
            self.moving_dot.x=0

    def on_draw(self):
        self.clear()
        self.moving_dot.draw()

if __name__=="__main__":
    window= MovingScene()
    pyglet.app.run()
