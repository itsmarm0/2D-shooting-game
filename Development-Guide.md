# Blackjack Development Guide

## Phase 1 — Core architecture

**Goal:** model a standard deck and deal cards using independent C# classes. Learn each class before moving to the next.

### Step 1: Card.cs

`Suit` and `Rank` are enums: a fixed set of named values. `Card` stores rank, suit and face orientation. The constructor initializes identity; get-only properties prevent accidental changes. `Flip()` changes state. `ToString()` displays a face-down placeholder or card name. This is display behavior, not a security boundary.

Exercise: create a card, print it, flip it and print again.

### Step 2: Deck.cs

The constructor creates 52 cards using nested loops. A private `List<Card>` stores the deck; `Count` and `IsEmpty` expose read-only state. `Draw()` removes the last list element (the top of the deck) and returns the card. Drawing from an empty deck throws an exception. `Shuffle()` implements Fisher–Yates with an optional random generator for repeatable checks.

Exercise: draw one card and verify Count becomes 51. Then shuffle a new deck and verify it still contains 52 unique cards.

### Step 3: Player.cs

Each player has a name and a private hand. `Receive()` adds a card; `RevealHand()` reveals all hidden cards; `ClearHand()` empties the hand. The read-only collection prevents callers from directly adding or removing cards, but individual cards remain mutable.

Exercise: give a player two cards and reveal the hand twice; both cards should remain face up.

### Step 4: Console integration

The console program creates four players, deals two rounds, then gives players 2 and 3 one extra card. The deck is intentionally not shuffled so the demo is predictable. Expected output (derived from the source, not an executed transcript):

```
Player 1
  King of Spades
  Nine of Spades
Player 2
  Queen of Spades
  Eight of Spades
  Five of Spades
Player 3
  Jack of Spades
  Seven of Spades
  Four of Spades
Player 4
  Ten of Spades
  Six of Spades
Cards remaining: 42
```

### Step 5: Verification

Run the checks project using the command in README. Eight PASS lines are expected. These checks cover deck size, drawing, flipping, revealing, clearing, card uniqueness after shuffle and empty-deck behavior. They do not establish statistical shuffle fairness or test blackjack rules.

## Phase 2 — Blackjack rules (planned)

Implement a HandEvaluator (face cards = 10; aces = 1 or 11 without exceeding 21 when possible), GameRound and round state. Add Hit and Stand, dealer draws below 17 and stands on all 17s, bust detection, natural blackjack and ties. Start without betting, splitting, doubling or insurance. Add tests for multiple aces, natural blackjack, busts and ties. Replace the four-player demo with a playable one-player-versus-dealer console game.

## Phase 3 — Unity integration (planned)

Adapt core APIs to the selected Unity version. Keep rules independent of MonoBehaviour. Create a 2D scene with player/dealer hand containers, card prefabs, score labels, Hit/Stand/New Round buttons and a controller that translates UI events into game actions. Verify button state and hidden dealer card behavior.

## Phase 4 — Visual polish (planned)

Create or license card artwork, animate dealing and flipping, add sound and feedback, responsive layout, keyboard input and accessible contrast. Test repeated rounds and rapid input. Document asset licenses.

## Phase 5 — GitHub release (planned)

Write a concise README with screenshots, gameplay GIF, controls, architecture and build instructions. Add a license for original code and attribution for third-party assets. Exclude Unity Library, Temp, Logs and build artifacts. Add automated tests and a playable release. Do not publish course starter code or proprietary DLLs.

## Milestone checklist

- [ ] Install SDK and run console demo.
- [ ] Run all checks successfully.
- [ ] Explain each class and method without copying the guide.
- [ ] Commit Phase 1 to Git.
- [ ] Implement and test Phase 2 rules.
- [ ] Integrate Unity and polish.
- [ ] Publish portfolio release.
