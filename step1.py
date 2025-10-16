import pyglet
from pyglet import shapes

class StaticScene(pyglet.window.Window):
    def __init__(self):
        super().__init__(width=500, height=600, caption="Pyglet static scene")

        self.static_circle=shapes.Circle(x=400, y=300, radius=50, color=(255, 100,0))

    def on_draw(self):
        self.clear()
        self.static_circle.draw()

if __name__=="__main__":
    window=StaticScene()
    pyglet.app.run()