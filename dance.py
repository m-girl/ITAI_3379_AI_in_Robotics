"""
dance.py - PiCar-X Dance Party (final project)
ITAI 3379 AI in Robotics, Group 2: Mary Ann Mastri, Kolapo Mogaji, Rayyaan Haamid
Started from a script generated with an AI chat assistant; debugged with the professor.

The PiCar-X plays a song through the speaker and performs a dance routine
(steering wiggles, camera head-bobs and head-shakes, forward/back shuffles,
and a spin) while streaming live video from its camera to a web browser.

Run on the Pi:
    cd ~/picar-x/example
    python3 dance.py
Then open the printed link (http://<pi-ip>:9000/mjpg) in a browser and press Enter.

Needs song.wav in the same folder as this file.
"""

from picarx import Picarx          # SunFounder library: drive motors + servos
from robot_hat import Music        # SunFounder library: audio playback
from vilib import Vilib            # SunFounder library: camera + web stream
import time
import os
import subprocess
import traceback

# ---------------- Settings ----------------
SPEED = 30        # keep it low so the car stays on the mat
VOLUME = 100      # 0 to 100
STREAM = True     # live video in a browser
RECORD = False    # True = also save a video file (heavier on the Pi)

HERE = os.path.dirname(os.path.abspath(__file__))
SONG = os.path.join(HERE, 'song.wav')

# Stop early with a clear message if the song file is missing
if not os.path.exists(SONG):
    raise SystemExit(f"Song not found: {SONG}\nRun: python3 make_song.py")

px = Picarx()
music = Music()
camera_on = False
recording = False


# ---------------- Video helpers ----------------
def get_ip():
    """Return the Pi's IP address so we can print the video link."""
    try:
        out = subprocess.check_output(['hostname', '-I']).decode().split()
        return out[0] if out else 'YOUR_PI_IP'
    except Exception:
        return 'YOUR_PI_IP'


def start_video():
    """Start the camera and web stream. If it fails, the dance still runs."""
    global camera_on, recording
    try:
        Vilib.camera_start(vflip=False, hflip=False)
        time.sleep(1)
        if STREAM:
            Vilib.display(local=False, web=True)
            time.sleep(3)  # let the camera warm up
        camera_on = True
        print(f"\nWatch live at: http://{get_ip()}:9000/mjpg\n")
        if RECORD:
            Vilib.rec_video_set["path"] = HERE
            Vilib.rec_video_set["name"] = 'dance_video'
            Vilib.rec_vid_start()
            recording = True
            print("Recording to", HERE)
    except Exception:
        print("\nVIDEO FAILED (the dance will continue without it):")
        traceback.print_exc()


def stop_video():
    """Stop recording (if on) and close the camera."""
    try:
        if recording:
            Vilib.rec_vid_stop()
        if camera_on:
            Vilib.camera_close()
    except Exception:
        traceback.print_exc()


# ---------------- Dance moves ----------------
def wiggle(times=4):
    """Turn the front wheels left and right (steering servo)."""
    for _ in range(times):
        px.set_dir_servo_angle(25)
        time.sleep(0.25)
        px.set_dir_servo_angle(-25)
        time.sleep(0.25)
    px.set_dir_servo_angle(0)


def head_bob(times=4):
    """Nod the camera up and down (tilt servo)."""
    for _ in range(times):
        px.set_cam_tilt_angle(25)
        time.sleep(0.25)
        px.set_cam_tilt_angle(-10)
        time.sleep(0.25)
    px.set_cam_tilt_angle(0)


def head_shake(times=4):
    """Shake the camera left and right (pan servo)."""
    for _ in range(times):
        px.set_cam_pan_angle(30)
        time.sleep(0.25)
        px.set_cam_pan_angle(-30)
        time.sleep(0.25)
    px.set_cam_pan_angle(0)


def shuffle():
    """Short step forward, then back (drive motors)."""
    px.forward(SPEED)
    time.sleep(0.5)
    px.backward(SPEED)
    time.sleep(0.5)
    px.stop()


def spin():
    """Turn the wheels hard and drive in a circle."""
    px.set_dir_servo_angle(30)
    px.forward(SPEED)
    time.sleep(1.5)
    px.stop()
    px.set_dir_servo_angle(0)


# ---------------- Main program ----------------
try:
    start_video()
    input("Open the video link now, then press Enter to start the dance...")

    music.music_set_volume(VOLUME)
    music.music_play(SONG)
    time.sleep(0.5)

    # The routine repeats 5 times while the song plays
    for _ in range(5):
        wiggle()
        head_bob()
        shuffle()
        head_shake()
        spin()
        shuffle()

except KeyboardInterrupt:
    pass  # Ctrl+C stops the dance cleanly

finally:
    # Always runs: stop the music, stop the car, center every servo, close camera
    music.music_stop()
    px.stop()
    px.set_dir_servo_angle(0)
    px.set_cam_pan_angle(0)
    px.set_cam_tilt_angle(0)
    stop_video()
