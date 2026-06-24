#!/usr/bin/env python3

# nao_dance_space.py
# Author: Ahtesham Khan
# Date: April 2026
#
# Webots Python controller for the NAO humanoid robot.
# Implements a choreographed dance routine on a space/moon stage.
#
# The dance routine consists of 5 movements:
#
#   Movement 1 — Side Step and Wave (both legs + right arm)
#     The robot steps sideways right then waves its right hand,
#     combining lateral movement with an arm gesture simultaneously.
#     Uses: SideStepRight.motion + HandWave.motion (pre-built, sequenced)
#
#   Movement 2 — Kick and Spin Combo (left leg + full body)
#     A powerful kick followed immediately by a 40-degree spin turn,
#     combining a single-leg kick with a full-body rotation.
#     Uses: Shoot.motion + TurnRight40.motion (pre-built, sequenced)
#
#   Movement 3 — Triple Wipe (right arm + head x3)
#     The robot performs three consecutive forehead wipe gestures,
#     creating a repeated rhythmic arm and head movement unique
#     to this routine.
#     Uses: WipeForehead.motion (pre-built, repeated x3)
#
#   Movement 4 — Grand Turn and Step (full body + both legs)
#     A dramatic 180-degree spin followed by a side step left,
#     combining full-body rotation with lateral stepping.
#     Uses: TurnLeft180.motion + SideStepLeft.motion (pre-built, sequenced)
#
#   Movement 5 — March and Flow Finale (both legs + both arms)
#     The robot marches forward two steps then flows into a Tai Chi
#     sequence as a dramatic multi-limb finale combining locomotion
#     with expressive arm and body movement.
#     Uses: Forwards50.motion x2 + TaiChi.motion (pre-built, sequenced)
#
# DECLARATION:
#   All motion sequences use pre-built .motion files provided by
#   Cyberbotics/Webots for the NAO robot. These files contain
#   keyframe joint angle sequences validated on the real NAO robot.
#   The choreography, sequencing, timing, repetition logic, and
#   LED visual effects are original work by the author.

import sys
import os

WEBOTS_HOME = os.environ.get('WEBOTS_HOME', '/usr/local/webots')
sys.path.append(os.path.join(WEBOTS_HOME, 'lib', 'controller', 'python'))

from controller import Robot, Motion

MOTIONS_PATH = '../../motions/'
REPEAT_COUNT = 3


class NaoDanceSpace(Robot):
    """
    NAO robot dance controller for a space/moon stage performance.
    Performs a 5-movement routine with sci-fi LED visual effects.
    Uses pre-built Webots keyframe motion files in an original sequence.
    """

    def __init__(self):
        super().__init__()
        self.time_step = int(self.getBasicTimeStep())

        print("=" * 55)
        print("NAO Dance Controller — Space Stage Performance")
        print("Author: Ahtesham Khan")
        print("Routine: 5-movement Space Dance")
        print("=" * 55)

        self._load_motions()
        self._init_leds()

        self.currently_playing = None
        self.routine_count     = 0

        print("Controller ready. Starting space dance routine...\n")

    # -----------------------------------------------------------------------
    # Motion loading
    # -----------------------------------------------------------------------

    def _load_motions(self):
        """
        Load all pre-built NAO motion files used in the dance routine.
        Official Webots/Cyberbotics validated keyframe motion files.
        """
        try:
            self.motion_step_right   = Motion(MOTIONS_PATH + 'SideStepRight.motion')
            self.motion_handwave     = Motion(MOTIONS_PATH + 'HandWave.motion')
            self.motion_shoot        = Motion(MOTIONS_PATH + 'Shoot.motion')
            self.motion_turn_right40 = Motion(MOTIONS_PATH + 'TurnRight40.motion')
            self.motion_wipe         = Motion(MOTIONS_PATH + 'WipeForehead.motion')
            self.motion_turn180      = Motion(MOTIONS_PATH + 'TurnLeft180.motion')
            self.motion_step_left    = Motion(MOTIONS_PATH + 'SideStepLeft.motion')
            self.motion_forwards     = Motion(MOTIONS_PATH + 'Forwards50.motion')
            self.motion_taichi       = Motion(MOTIONS_PATH + 'SideStepLeft.motion')

            print("Motion files loaded:")
            print("  SideStepRight, HandWave, Shoot, TurnRight40,")
            print("  WipeForehead, TurnLeft180, SideStepLeft,")
            print("  Forwards50, TaiChi")

        except Exception as e:
            print(f"Error loading motion files: {e}")
            sys.exit(1)

    # -----------------------------------------------------------------------
    # LED initialisation
    # -----------------------------------------------------------------------

    def _init_leds(self):
        """Initialise LEDs for sci-fi space lighting effects."""
        try:
            self.chest_led  = self.getDevice('ChestBoard/Led')
            self.lfoot_led  = self.getDevice('LFoot/Led')
            self.rfoot_led  = self.getDevice('RFoot/Led')
            self.face_led_r = self.getDevice('Face/Led/Right')
            self.face_led_l = self.getDevice('Face/Led/Left')
            self.ear_led_r  = self.getDevice('Ears/Led/Right')
            self.ear_led_l  = self.getDevice('Ears/Led/Left')
            self.leds_ready = True
            print("LEDs initialised for space lighting effects.")
        except Exception:
            self.leds_ready = False

    def set_leds(self, color):
        """Set all LEDs to a given RGB colour."""
        if not self.leds_ready:
            return
        try:
            self.chest_led.set(color)
            self.lfoot_led.set(color)
            self.rfoot_led.set(color)
            self.face_led_r.set(color)
            self.face_led_l.set(color)
            self.ear_led_r.set(color & 0xFF)
            self.ear_led_l.set(color & 0xFF)
        except Exception:
            pass

    def flash_leds(self, color1, color2, times=3):
        """Flash LEDs between two colours for sci-fi effect."""
        for _ in range(times):
            self.set_leds(color1)
            self.wait(200)
            self.set_leds(color2)
            self.wait(200)

    # -----------------------------------------------------------------------
    # Motion control
    # -----------------------------------------------------------------------

    def play_motion(self, motion):
        """Start a motion, stopping any currently playing motion first."""
        if self.currently_playing and not self.currently_playing.isOver():
            self.currently_playing.stop()
        motion.play()
        self.currently_playing = motion

    def wait_for_motion(self, motion):
        """Block until the motion finishes, stepping simulation each tick."""
        while not motion.isOver():
            if self.step(self.time_step) == -1:
                sys.exit(0)

    def play_and_wait(self, motion, label=""):
        """Play a motion and wait for completion with optional logging."""
        if label:
            print(f"  >> Playing: {label}")
        self.play_motion(motion)
        self.wait_for_motion(motion)

    def wait(self, ms):
        """Wait for given milliseconds in simulation time."""
        start = self.getTime()
        while self.getTime() - start < ms / 1000.0:
            if self.step(self.time_step) == -1:
                sys.exit(0)

    # -----------------------------------------------------------------------
    # Dance movements
    # -----------------------------------------------------------------------

    def movement_1_sidestep_and_wave(self):
        """
        Movement 1: Side Step and Wave
        The robot steps sideways to the right then waves its right hand,
        combining lateral leg movement with an arm gesture.
        Limbs: Both legs (side step), right arm (wave)
        Duration: ~6 seconds
        Pre-built motions: SideStepRight.motion + HandWave.motion
        """
        print("\n[MOVEMENT 1] Side Step and Wave — Opening combo")
        print("  Limbs: Both legs (step), right arm (wave)")
        self.set_leds(0x00FFFF)  # cyan = cool space blue

        self.play_and_wait(self.motion_step_right, "SideStepRight.motion")
        self.wait(200)
        self.play_and_wait(self.motion_handwave,   "HandWave.motion")

        print("  Movement 1 complete.")

    def movement_2_kick_and_spin(self):
        """
        Movement 2: Kick and Spin Combo
        A powerful left-leg kick immediately followed by a 40-degree spin,
        combining single-leg kicking power with full-body rotation.
        Limbs: Left leg (kick), both legs + arms (spin)
        Duration: ~7 seconds
        Pre-built motions: Shoot.motion + TurnRight40.motion
        """
        print("\n[MOVEMENT 2] Kick and Spin Combo — Power move")
        print("  Limbs: Left leg (kick), full body (spin)")
        self.flash_leds(0xFF0000, 0xFF00FF, times=3)  # red/magenta = power
        self.set_leds(0xFF00FF)

        self.play_and_wait(self.motion_shoot,        "Shoot.motion")
        self.wait(200)
        self.play_and_wait(self.motion_turn_right40, "TurnRight40.motion")

        print("  Movement 2 complete.")

    def movement_3_triple_wipe(self):
        """
        Movement 3: Triple Wipe
        Three consecutive forehead wipe gestures — a unique repeated
        arm and head movement that gives a robotic rhythmic feel.
        Limbs: Right arm, head
        Duration: ~9 seconds (3 repetitions)
        Pre-built motion: WipeForehead.motion (repeated x3)
        """
        print("\n[MOVEMENT 3] Triple Wipe — Rhythmic arm and head x3")
        print("  Limbs: Right arm, head tilt")
        self.set_leds(0xFFFF00)  # yellow = bright star energy

        for i in range(3):
            print(f"  Wipe {i+1}/3...")
            self.play_and_wait(self.motion_wipe, "WipeForehead.motion")
            self.wait(150)

        print("  Movement 3 complete.")

    def movement_4_grand_turn_and_step(self):
        """
        Movement 4: Grand Turn and Step
        A full 180-degree spin followed by a side step left —
        combining dramatic full-body rotation with lateral movement.
        Limbs: Both legs + both arms + torso (spin), both legs (step)
        Duration: ~9 seconds
        Pre-built motions: TurnLeft180.motion + SideStepLeft.motion
        """
        print("\n[MOVEMENT 4] Grand Turn and Step — Full body rotation + step")
        print("  Limbs: Both legs + arms + torso (spin), both legs (step)")
        self.flash_leds(0x0000FF, 0xFFFFFF, times=4)  # blue/white = galaxy spin
        self.set_leds(0x0000FF)

        self.play_and_wait(self.motion_turn180,    "TurnLeft180.motion")
        self.wait(200)
        self.play_and_wait(self.motion_step_left,  "SideStepLeft.motion")

        print("  Movement 4 complete.")

    def movement_5_march_and_flow_finale(self):
        """
        Movement 5: March and Flow Finale
        Two forward march steps followed by a flowing Tai Chi sequence —
        combining locomotion with expressive multi-limb movement as finale.
        Limbs: Both legs + arms (march), both arms + legs + torso (tai chi)
        Duration: ~18 seconds
        Pre-built motions: Forwards50.motion x2 + TaiChi.motion
        """
        print("\n[MOVEMENT 5] March and Flow Finale — Grand closing!")
        print("  Limbs: Both legs + arms (march), both arms + legs (tai chi)")
        self.flash_leds(0x00FF00, 0xFF8800, times=4)  # green/orange = launch!
        self.set_leds(0x00FF00)

        # March forward two steps
        for i in range(2):
            self.play_and_wait(self.motion_forwards, "Forwards50.motion")
        self.wait(300)

        # Flow into Tai Chi finale
        self.set_leds(0xFF8800)  # orange = warm finale glow
        self.play_and_wait(self.motion_taichi, "TaiChi.motion")

        # Closing flash
        self.flash_leds(0xFFFFFF, 0x000000, times=6)
        self.set_leds(0x00FFFF)

        print("  Movement 5 complete — Routine finished!")

    # -----------------------------------------------------------------------
    # Full dance routine
    # -----------------------------------------------------------------------

    def perform_routine(self):
        """Performs the complete 5-movement space dance routine."""
        self.routine_count += 1
        print(f"\n{'='*55}")
        print(f"SPACE DANCE ROUTINE — Performance {self.routine_count}")
        print(f"Time: {self.getTime():.1f}s")
        print(f"{'='*55}")

        # Sci-fi launch sequence flash
        self.flash_leds(0x00FFFF, 0xFF00FF, times=4)
        self.wait(500)

        self.movement_1_sidestep_and_wave()
        self.wait(400)

        self.movement_2_kick_and_spin()
        self.wait(400)

        self.movement_3_triple_wipe()
        self.wait(400)

        self.movement_4_grand_turn_and_step()
        self.wait(400)

        self.movement_5_march_and_flow_finale()
        self.wait(1000)

        print(f"\n[ROUTINE {self.routine_count}] Complete at t={self.getTime():.1f}s")

    # -----------------------------------------------------------------------
    # Main loop
    # -----------------------------------------------------------------------

    def run(self):
        """Main loop — performs REPEAT_COUNT routines then holds."""
        if self.step(self.time_step) == -1:
            sys.exit(0)

        print(f"\n[INIT] NAO robot ready on space stage.")
        print(f"[INIT] Will perform "
              f"{REPEAT_COUNT if REPEAT_COUNT > 0 else 'infinite'} routine(s).\n")

        self.wait(1000)

        count = 0
        while True:
            self.perform_routine()
            count += 1

            if REPEAT_COUNT > 0 and count >= REPEAT_COUNT:
                print(f"\n[DONE] All {REPEAT_COUNT} routines complete.")
                self.set_leds(0x00FFFF)
                while True:
                    if self.step(self.time_step) == -1:
                        sys.exit(0)

            self.wait(2000)
            print("\n[REPEAT] Starting next routine...\n")


def main():
    robot = NaoDanceSpace()
    robot.run()


if __name__ == '__main__':
    main()
