import math
import random
from collections import Counter

import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

WINDOW = "RPS Smart"

# colors are in Blue, Green, Red order
WHITE = (255, 255, 255)
YELLOW = (0, 255, 255)
GREEN = (0, 255, 0)
RED = (0, 0, 255)
DARK = (30, 30, 30)

options = vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1,
)
landmarker = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
cv2.namedWindow(WINDOW, cv2.WINDOW_NORMAL)
cv2.resizeWindow(WINDOW, 1280, 720)


def get_move(p):
    # True = finger is up: index, middle, ring, pinky
    up = []
    for tip in (8, 12, 16, 20):
        up.append(math.dist(p[tip], p[0]) > math.dist(p[tip - 2], p[0]) * 1.1)

    if up == [False, False, False, False]:
        return "ROCK"
    if up == [True, True, False, False]:
        return "SCISSORS"
    if up == [True, True, True, True]:
        return "PAPER"
    return "?"


MOVES = ["ROCK", "PAPER", "SCISSORS"]
BEATS = {"ROCK": "SCISSORS", "PAPER": "ROCK", "SCISSORS": "PAPER"}
LOSES_TO = {"SCISSORS": "ROCK", "ROCK": "PAPER", "PAPER": "SCISSORS"}

# memory: after each move, what did you play next?
after = {"ROCK": Counter(), "PAPER": Counter(), "SCISSORS": Counter()}


def computer_move(last):
    # nothing learned yet: play at random
    if last == "" or not after[last]:
        return random.choice(MOVES)
    # guess your most common next move, then play what beats it
    guess = after[last].most_common(1)[0][0]
    return LOSES_TO[guess]


def get_winner(you, computer):
    if you == computer:
        return "DRAW"
    if BEATS[you] == computer:
        return "YOU WIN"
    return "COMPUTER WINS"


def write(text, x, y, size, color):
    cv2.putText(frame, text, (x, y),
                cv2.FONT_HERSHEY_SIMPLEX, size, color, 3)


you = ""
computer = ""
winner = ""
color = WHITE
your_score = 0
computer_score = 0

timestamp = 0

while True:
    ok, frame = cap.read()
    if not ok:
        print("Camera not found")
        break

    frame = cv2.resize(cv2.flip(frame, 1), (1280, 720))
    h, w = frame.shape[:2]

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    timestamp += 33
    result = landmarker.detect_for_video(image, timestamp)

    move = "Show your hand"
    if result.hand_landmarks:
        hand = result.hand_landmarks[0]
        points = [(int(q.x * w), int(q.y * h)) for q in hand]
        for point in points:
            cv2.circle(frame, point, 6, GREEN, -1)
        move = get_move(points)

    # top bar: your live move and the score
    cv2.rectangle(frame, (0, 0), (w, 90), DARK, -1)
    write(move, 30, 60, 1.5, YELLOW)
    write(f"You {your_score} : {computer_score} Computer", 720, 60, 1.5, WHITE)

    # bottom bar: the last round
    cv2.rectangle(frame, (0, h - 150), (w, h), DARK, -1)
    if winner == "":
        write("Press SPACE to play, Q to quit", 30, h - 60, 1.5, WHITE)
    else:
        write(f"You: {you}   Computer: {computer}", 30, h - 95, 1.3, WHITE)
        write(winner, 30, h - 25, 1.8, color)

    cv2.imshow(WINDOW, frame)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord(" ") and move in BEATS:
        # the computer picks first, using only your old moves
        computer = computer_move(you)
        if you != "":
            after[you][move] += 1
        you = move
        winner = get_winner(you, computer)
        if winner == "YOU WIN":
            your_score += 1
            color = GREEN
        elif winner == "COMPUTER WINS":
            computer_score += 1
            color = RED
        else:
            color = YELLOW

cap.release()
landmarker.close()
cv2.destroyAllWindows()