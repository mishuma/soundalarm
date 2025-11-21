def on_sound_loud():
    global cooldown
    if cooldown:
        return
    cooldown = True
    for index in range(2):
        music.play_tone(880, music.beat(BeatFraction.QUARTER))
        basic.show_icon(IconNames.SQUARE)
        basic.pause(200)
        basic.clear_screen()
        basic.pause(200)
    basic.pause(5000)
    # 5 seconds
    cooldown = False
input.on_sound(DetectedSound.LOUD, on_sound_loud)

cooldown = False
input.set_sound_threshold(SoundThreshold.LOUD, 150)