# PiCar-X Dance Party

ITAI 3379 AI in Robotics · Final Exam · Group 2 (Houston Community College)
Team: Mary Ann Mastri, Kolapo Mogaji, Rayyaan Haamid. Final project and write-up: Mary Ann Mastri and Kolapo Mogaji.

The PiCar-X dances to a song while it streams live video from its camera to a web browser.

## Hardware
- SunFounder PiCar-X on a Raspberry Pi 5 with the Robot HAT
- Speaker (through the Robot HAT)
- Pi camera on the pan/tilt mount

## Before you run
1. Calibrate the PiCar-X so the steering, camera pan and camera tilt servos are centered.
2. Put `song.wav` in the same folder as `dance.py` (`~/picar-x/example`).
3. Make sure no older copy is still running:
   ```
   sudo pkill -f dance.py
   sudo pkill -f cam_test.py
   ```

## Run
```
cd ~/picar-x/example
python3 dance.py
```
1. Open the printed link in a browser on the same Wi-Fi (in class it was `http://10.29.53.118:9000/mjpg`).
2. Press Enter. The song starts and the car dances.
3. Press Ctrl+C at any time to stop safely.

## Settings (top of dance.py)
| Setting | Default | Meaning |
|---|---|---|
| `SPEED` | 30 | Drive speed; keep it low so the car stays on the mat |
| `VOLUME` | 100 | Speaker volume, 0 to 100 |
| `STREAM` | True | Live video in a browser |
| `RECORD` | False | Also save a video file on the Pi |

## The routine
The program repeats six moves 5 times: `wiggle` → `head_bob` → `shuffle` → `head_shake` → `spin` → `shuffle`.

| Move | Part used | What it does |
|---|---|---|
| `wiggle()` | Steering servo | Front wheels swing ±25° four times |
| `head_bob()` | Camera tilt servo | Camera nods +25° / −10° four times |
| `head_shake()` | Camera pan servo | Camera turns ±30° four times |
| `shuffle()` | Drive motors | 0.5 s forward, 0.5 s back |
| `spin()` | Steering + motors | Wheels at 30°, drives in a circle for 1.5 s |

When it ends, or after Ctrl+C or an error, the `finally` block stops the music and motors, recenters all servos and closes the camera.

## Built on (seeded) vs. built by us
**Seeded / reused**
- SunFounder PiCar-X calibration program and examples (`~/picar-x/example`), including example 7 (computer vision)
- SunFounder `picarx`, `robot_hat` (Music) and `vilib` (camera stream) libraries
- The starting `dance.py` (about 56 lines, with the five dance moves) was generated with an AI chat assistant
- The professor helped us debug it so it would run, and re-routed the camera cable the tilt servo was tangling

**Built by us**
- Chose the project: a dance with music and live video
- Calibrated the car and dealt with a loose wheel and left/right drift
- Got the code running on the Pi (right folder, re-paste with nano, check with `wc -l`)
- Extended the program, with the AI assistant, to 132 lines: live video stream, printed watch-live link, press-Enter start, dance continues if the camera fails
- Tested it and recorded the final dance

## Videos
- Final dance: https://youtube.com/shorts/Ukic2S8irss
- Session 1, calibration: https://www.youtube.com/watch?v=dsB4V4WfMjg
- Session 2, debugging with the professor: https://www.youtube.com/watch?v=fxuEa5DgZCw
