# CMPUT 455 Assignment 1 starter code
# Implement the specified commands to complete the assignment
# Full assignment specification and game rules on Canvas

from sys import stderr
from typing import List, Dict, Callable
import random

def not_yet() -> bool:
    raise NotImplementedError("Command not implemented.")
    return False

def print_error(error: str) -> None:
    print(error, file = stderr)

CommandMap = Dict[str, Callable[[str], bool]]


class CommandInterface:
    def __init__(self) -> None:
        # you can add your own initialisation here
        self.commands: CommandMap = {
            "help": self.cmd_help,
            "heapgo": self.cmd_heapgo,
            "show": self.cmd_show,
            "toplay": self.cmd_toplay,
            "play": self.cmd_play,
            "legal": self.cmd_legal,
            "genmove": self.cmd_genmove,
            "score": self.cmd_score,
            "winner": self.cmd_winner,
            }

        self.komi = 0.0
        self.game = []
        self.current_player = ""
        self.black_score = 0
        self.white_score = 0.0

#============================================================================
# You need to implement the following methods.
#============================================================================

    #Takes in a string and identifies key information
    def cmd_heapgo(self, args: str) -> bool:
        parts = args.strip().split(maxsplit = 1)

        if len(parts) != 2:
            return False

        komi_string, game_string = parts

        self.white_score = 0
        self.komi = float(komi_string)
        self.white_score = self.komi
        self.black_score = 0

        game = eval(game_string)

        if type(game) != list:
            return False

        self.game = []
        for heap in game:
            self.game.append(list(heap))

        if self.komi > 0:
            self.current_player = "b"
        else:
            self.current_player = "w"

        return True
        
    def cmd_show(self, args: str) -> bool:

        if self.game != None:
            print(f"k {self.komi} {self.game}")
            return True
        else:
            return False

    def cmd_toplay(self, args: str) -> bool:

        if args == "b" or args == "w":
            self.current_player = str(args)
            return True
        else:
            return False

    def cmd_play(self, args: str) -> bool:
        heap = int(args)
        if heap >= 0 and heap <= len(self.game) - 1:

            player = self.current_player
            score = 0
            while len(self.game[heap]) > 0:
                top_of_heap = len(self.game[heap]) - 1
                if self.game[heap][top_of_heap][0] == player:
                    score+= self.game[heap][top_of_heap][1]
                    del(self.game[heap][top_of_heap])
                else:
                    score+= self.game[heap][top_of_heap][1]
                    del(self.game[heap][top_of_heap])
                    break
            
            if score == 0:
                return False

            if player == "b":
                self.black_score += score
                self.cmd_toplay("w")
            else:
                self.white_score += score
                self.cmd_toplay("b")

            return True
        else:
            return False
        
    def cmd_legal(self, args: str) -> bool:
        heap = int(args)
        if heap >= 0 and heap <= len(self.game) - 1:

            if len(self.game[heap]) > 0:
                print("yes")
                return True
            else:
                print("no")
                return True

        else:
            print("no")
            return True

    def cmd_genmove(self, args: str) -> bool:

        valid_heap = False

        moves = []
        for i in range(0, len(self.game) - 1):
            moves.append(i)

        while not valid_heap and len(moves) > 0:
            heap = random.randint(0, len(self.game) - 1)
            if len(self.game[heap]) > 0:
                        valid_heap = True
            else: del(moves[i])


        print(heap)

        player = self.current_player
        score = 0
        while len(self.game[heap]) > 0:
            top_of_heap = len(self.game[heap]) - 1

            if self.game[heap][top_of_heap][0] == player:
                score+= self.game[heap][top_of_heap][1]
                del(self.game[heap][top_of_heap])
            else:
                score+= self.game[heap][top_of_heap][1]
                del(self.game[heap][top_of_heap])
                break

        if player == "b":
            self.black_score += score
            self.cmd_toplay("w")
        else:
            self.white_score += score
            self.cmd_toplay("b")
        return True

    def cmd_score(self, args: str) -> bool:

        print(f"b {self.black_score} w {self.white_score} ")
        return True
    
    def cmd_winner(self, args: str) -> bool:

        game_over = True
        for heap in self.game:
            if len(heap) != 0:
                game_over = False

        if game_over == True:
            if self.black_score - self.white_score > 0:
                print("b")
            else:
                print("w")
                                            
        return game_over
#============================================================================
# End of functions requiring implementation
#============================================================================

#============================================================================
# The code below should not need modification
# Anyway, you may change or add to this code as you see fit
# Examples:
# You can add class variables to __init__ above
# You can add better error messages
# You can put commands inside your own Heap Go class
# etc.
#============================================================================
    # List available commands
    def cmd_help(self, ignore_args: str) -> bool:
        print("\nKnown commands:")
        for cmd in self.commands:
            print(cmd)
        return True

    def process_command(self, cmd_name: str, cmd_args: str) -> None:
        # Try to find command, None if wrong name
        status = "= -1"
        cmd = self.commands.get(cmd_name)
        if cmd:
            try:
                if cmd(cmd_args): # success!
                    status = "= 1"
            except Exception as e:
                print_error(f"Command {cmd_name} with arguments {cmd_args} failed with exception: {e}")
        else:
            print_error("Unknown command. Type 'help' for commands.")
        print(status)
    
    def main_loop(self) -> None:
        process_commands = True
        while process_commands:
            try:
                line = input()
            except EOFError:
                break
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(maxsplit=1)
            cmd_name = parts[0] #alsdjf;aslidfj
            if cmd_name == "exit":
                process_commands = False
                continue
            cmd_args = parts[1] if len(parts) > 1 else ""
            self.process_command(cmd_name, cmd_args)

if __name__ == "__main__":
    interface = CommandInterface()
    interface.main_loop()

