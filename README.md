# nao_dance_space

**NAO Humanoid Robot Dance Routine — Space Stage**

A choreographed 5-movement dance routine for the NAO H25 V5.0 robot
performed on a space/moon stage with a starfield background and metallic floor.

---

## Dance Routine Summary

| # | Movement | Limbs | Motion File(s) |
|---|---|---|---|
| 1 | Side Step and Wave | Both legs + right arm | SideStepRight + HandWave (pre-built, sequenced) |
| 2 | Kick and Spin Combo | Left leg + full body | Shoot + TurnRight40 (pre-built, sequenced) |
| 3 | Triple Wipe (x3) | Right arm + head | WipeForehead (pre-built, repeated x3) |
| 4 | Grand Turn and Step | Full body + both legs | TurnLeft180 + SideStepLeft (pre-built, sequenced) |
| 5 | March and Flow Finale | Both legs + arms + torso | Forwards50 x2 + TaiChi (pre-built, sequenced) |

**Declaration:** All individual motion sequences use pre-built `.motion` files
provided by Cyberbotics/Webots for the NAO robot. The choreography,
sequencing, timing, repetition logic, and LED visual effects are original
work by the author.

---

## Environment

This project uses a **space stage** setting with:
- Stars background (dark space atmosphere)
- Metallic grey floor (moon/space station surface)
- Blue-tinted point light from above
- Open 10x10 metre performance space

---

## How to Run

```bash
export WEBOTS_HOME=/usr/local/webots

sudo mkdir -p /usr/local/webots/projects/robots/softbank/nao/controllers/nao_dance_space
sudo cp ~/dance_ws_space/src/nao_dance_space/controllers/nao_dance_space.py \
  /usr/local/webots/projects/robots/softbank/nao/controllers/nao_dance_space/

webots ~/dance_ws_space/src/nao_dance_space/worlds/nao_space_stage.wbt
```

---

## Git Commit History

```
commit 1  — "Initial commit: create ROS 2 package skeleton"
commit 2  — "Add space stage world with starfield and metallic floor"
commit 3  — "Add launch file to start Webots with space world"
commit 4  — "Add controller scaffold: motion loading and LED init"
commit 5  — "Implement Movement 1: Side Step and Wave combo"
commit 6  — "Implement Movement 2: Kick and Spin combo"
commit 7  — "Implement Movement 3: Triple Wipe x3"
commit 8  — "Implement Movement 4: Grand Turn and Step"
commit 9  — "Implement Movement 5: March and Flow Tai Chi Finale"
commit 10 — "Final tidy-up: sci-fi LED effects, repeat logic, add README"
```

---

## GitHub
https://github.com/valkerine0987/nao_dance_space

---

## License
MIT
