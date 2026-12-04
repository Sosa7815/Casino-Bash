# Casino Bash

Casino Bash is a text-based Python game where you explore a casino and play Roulette, Blackjack, and Slots using fictional money. You owe $500 and start with just $100. Your goal: build your balance to at least $500 and pay off your debt before your wife returns from vacation.

## Requirements

- Python 3.9 or newer
- A terminal (PowerShell, Command Prompt, Terminal, or a terminal in your code editor)

The game uses only Python's standard library. No extra packages are needed.

## How to run

1. Download this repository using **Code → Download ZIP**, then extract it. You can also clone it with Git:

   ```sh
   git clone https://github.com/Sosa7815/Casino-Bash.git
   ```

2. Open a terminal in the folder containing `escape.py`. If you cloned the repository, enter:

   ```sh
   cd Casino-Bash
   ```

3. Start the game:

   **Windows:**
   ```sh
   py escape.py
   ```

   **macOS / Linux:**
   ```sh
   python3 escape.py
   ```

   If your Python installation uses the `python` command, run `python escape.py` instead.

4. Type your choices at the prompts and press **Enter**.

## How to play

You begin at the Entrance. Move into the Main Hall and choose a game room. Entering a game room prompts you to place a bet.

```text
             Blackjack
                 |
Roulette --- Main Hall --- Slots
                 |
              Entrance
```

### Controls

| Input | Action |
| --- | --- |
| `w` | Move up / north |
| `a` | Move left / west |
| `s` | Move down / south |
| `d` | Move right / east |
| `p` | Play again while in a game room |
| `x` | Exit at a movement prompt |
| `c` | Cancel at the bet prompt |

Only the directions shown in the current room are available. From the Entrance, enter `w` to reach the Main Hall. From there, use `w` for Blackjack, `a` for Roulette, `d` for Slots, or `s` to return to the Entrance.

### Betting and winning

- Start with **$100** and aim for a balance of **$500 or more**.
- Bets must be whole numbers of at least **$5** and cannot exceed your current balance.
- Each win adds your bet to your balance; each loss subtracts it.
- The game ends in victory when your balance reaches $500 or more.
- The game ends in defeat if your balance falls below $5.
- Each new run starts over with $100; progress is not saved.

### Casino games

- **Roulette:** Choose `red` or `black`. Match the randomly selected color to win.
- **Slots:** Spin three symbols: cherry, lemon, or seven. All three must match to win.
- **Blackjack:** A simplified version using random card values from 1 to 10. Type `hit` to draw another card or `stand` to stop. Stay at or below 21 and beat the dealer, or win when the dealer busts. The dealer draws until reaching at least 17. Ties go to the dealer.

## Project files

- `escape.py` — the complete game, including room navigation, betting, and all three casino games.
- `README.md` — game overview and instructions for running and playing.
- `PROCEDURES.md` — original course submission procedures, retained for reference.
