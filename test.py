import pyglet.image

# Load the image
image = pyglet.image.load('arc.png')

# Create a window
window = pyglet.window.Window(width=image.width, height=image.height, caption='Pyglet + Arc issue')

@window.event
def on_draw():
    # Clear the window
    window.clear()
    # Draw the image at position (0, 0)
    image.blit(0, 0)

# Run the application
pyglet.app.run()