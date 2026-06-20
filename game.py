from client import Connection
from pynput import keyboard

import time
import os


class Game:
    def __init__(self) -> None:
        self.connection = Connection()
        self.new_dir_vector = None

    def run(self):
        self.init_input_handle()
        while True:
            data = self.connection.receive()

            frame = data.get("frame")
            print(frame)

            if data.get("state") != "CONTINUE":
                self.handle_game_over(data.get("state"))
                break

            time.sleep(data.get("sleep_second"))
            os.system('cls')

            self.connection.send(self.new_dir_vector)

        os.system("pause")

    # def run(self):
    #     self.init_input_handle()
    #     while True:
    #         print(self.connection.recv_frame())
    #         time.sleep(0.1)
    #         self.connection.send_new_direction(self.new_dir_vector)

    #         os.system('cls')

    #         state = self.connection.recv_state()
    #         if state.get("is_game_over"):
    #             print(f"Game over! {state.get("winner")} win!")
    #             break

    #     os.system("pause")

    def init_input_handle(self):
        listener = keyboard.Listener(on_press=lambda key: self.on_press(key))
        listener.start()

    # this callback would be called several times in a single game loop if pressing too fast
    # this issue is solved by separating the write(callback) and read(game loop) apart, so that
    # the game loop keeps its right of when to read the change.
    def on_press(self, key):
        char = None
        if hasattr(key, 'char'):
            char = key.char.lower()

        if key == keyboard.Key.up or char == 'w':
            self.new_dir_vector = [0, -1]
        elif key == keyboard.Key.down or char == 's':
            self.new_dir_vector = [0, 1]
        elif key == keyboard.Key.left or char == 'a':
            self.new_dir_vector = [-1, 0]
        elif key == keyboard.Key.right or char == 'd':
            self.new_dir_vector = [1, 0]

    def handle_game_over(self, state):
        if state == "P1WIN":
            print("game over, P1 win")
        elif state == "P2WIN":
            print("game over, P2 win")
        elif state == "DRAW":
            print("game over, draw")
