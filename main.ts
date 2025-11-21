input.onSound(DetectedSound.Loud, function () {
    if (cooldown) {
        return
    }
    cooldown = true
    for (let index = 0; index < 2; index++) {
        music.playTone(880, music.beat(BeatFraction.Quarter))
        basic.showIcon(IconNames.Square)
        basic.pause(200)
        basic.clearScreen()
        basic.pause(200)
    }
    basic.pause(5000)
    // 5 seconds
    cooldown = false
})
let cooldown = false
input.setSoundThreshold(SoundThreshold.Loud, 150)
