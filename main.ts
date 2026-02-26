let X = [
0,
1,
2,
3,
4,
4,
4,
4,
4,
3,
2,
1,
0,
0,
0,
0
]
let y = [
0,
0,
0,
0,
0,
1,
2,
3,
4,
4,
4,
4,
4,
3,
2,
1
]
music._playDefaultBackground(music.builtInPlayableMelody(Melodies.Ode), music.PlaybackMode.InBackground)
basic.forever(function () {
    for (let index = 0; index <= X.length - 1; index++) {
        led.plot(X[index], y[index])
        basic.pause(200)
        basic.clearScreen()
    }
})
