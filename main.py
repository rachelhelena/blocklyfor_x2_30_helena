music._play_default_background(music.built_in_playable_melody(Melodies.BIRTHDAY),
    music.PlaybackMode.IN_BACKGROUND)
x = [0, 1, 2, 3, 4, 4, 4, 4, 4, 3, 2, 1, 0, 0, 0, 0]
y = [0, 0, 0, 0, 0, 1, 2, 3, 4, 4, 4, 4, 4, 3, 2, 1]

def on_forever():
    index = 0
    while index <= len(x) - 1:
        led.plot(x[index], y[index])
        basic.pause(100)
        index += 1
    basic.pause(100)
    basic.clear_screen()
basic.forever(on_forever)
