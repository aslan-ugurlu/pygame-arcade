# PyGame Arcade

Eight small 2D arcade games written in Python with [pygame](https://www.pygame.org/): runners, shooters, a maze chase and a platform climber. Each game is a single script with its own game loop, sprites, collision handling and score/lives system.

<p align="center">
  <img src="screenshots/pacman.png" width="32%" alt="Pac-Man">
  <img src="screenshots/fisher_man.png" width="32%" alt="Fisher Man">
  <img src="screenshots/escape_the_accident.png" width="20%" alt="Escape The Accident">
</p>

## Games

| Game | Script | Controls | Goal |
|---|---|---|---|
| **Escape The Accident** | `escape_the_accident.py` | ← → / A D | Dodge oncoming traffic on a road that speeds up every second. Three lives, with extra-life pickups. |
| **Balloon Shooting** | `balloon_shooting.py` | A D move, Space fire | Shoot the rising balloons with a tank. |
| **Pac-Man** | `pacman.py` | W A S D | Eat every pellet in the maze while avoiding three ghosts. |
| **Dino Runner** | `dino_runner.py` | Space jump, R restart | Jump over the cacti for as long as you can. |
| **Ice Tower** | `ice_tower.py` | ← → move, Space jump | Climb platforms that keep scrolling up. |
| **Doodle** | `doodle.py` | A D | Bounce up an endless column of platforms. A propeller hat appears after 1000 points. |
| **Space Game** | `space_game.py` | A D move, Space fire | Shoot down UFOs before they get past you. Five lives. |
| **Fisher Man** | `fisher_man.py` | A D move boat, Space drop hook | Catch fish for points. Hooking a fish bone costs a point. |

<details>
<summary>More screenshots</summary>

| | |
|---|---|
| ![Dino Runner](screenshots/dino_runner.png) | ![Space Game](screenshots/space_game.png) |
| ![Balloon Shooting](screenshots/balloon_shooting.png) | ![Ice Tower](screenshots/ice_tower.png) |
| ![Doodle](screenshots/doodle.png) | |

</details>

## Running

Requires Python 3.10+.

```bash
pip install -r requirements.txt
python main.py              # choose from a menu
python main.py pacman       # or start a game directly
```

## Project layout

```
main.py          launcher menu
games/           one script per game, plus its sprites and sounds
screenshots/     images used in this README
```

## Türkçe

Python ve pygame ile yazılmış 8 küçük 2D arcade oyunu. Kurulum için `pip install -r requirements.txt` komutunu çalıştırın, ardından `python main.py` ile menüden bir oyun seçin.
