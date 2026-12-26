# Rock Paper Scissors with Hand Tracking

Play rock paper scissors against a computer that learns your habits, using a webcam.

## Features
- Recognises rock, paper and scissors from your hand
- Keeps score
- The computer remembers what you usually play after each move and tries to beat it
- It never looks at your current move before choosing

## Does the learning help?
I tested it on simulated players, 1000 games of 200 rounds each:

| Player | Computer wins |
| --- | --- |
| Fully random | 33% |
| Mild habit | 47% |
| Strong habit | 72% |

These are simulated players, not real people. The memory resets when the game closes.

## Built with
Python, OpenCV, MediaPipe

## How to run
```
python -m pip install -r requirements.txt
curl -o hand_landmarker.task https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
python rps.py
```
Press `Space` to play and `q` to quit.

## Note
A learning project, built step by step with help from AI.