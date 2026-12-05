<thought>*   Class: `RPGCharacter`
    *   Attributes: `name`, `hp`, `attack_power`, `defense`, `level`, `exp`.
    *   Methods to implement:
        *   `__init__`: Initialize attributes.
        *   `attack(other_character)`: Calculate damage (attack power - defense) and subtract from other character's HP.
        *   `heal()`: Increase HP by 10, max 100.
        *   `gain_exp(amount)`: Add experience, level up if `exp >= 100 * level`. Handle overflow.
        *   `level_up()`: Increase level (max 100), HP +20, attack +5, defense +5. Reset exp to 0 (Wait, the docstring for `gain_exp` says overflow should be used, but `level_up` says "return to zero experience points". I need to reconcile these).
        *   `is_alive()`: Return `True` if `hp > 0`.

    *   `attack(other_character)`:
        *   Damage = `self.attack_power - other_character.defense`.
        *   If damage < 0, it should probably be 0 (though not explicitly stated, it's standard RPG logic).
        *   `other_character.hp -= damage`.

    *   `heal()`:
        *   `self.hp += 10`.
        *   `if self.hp > 100: self.hp = 100`.
        *   Return `self.hp`.

    *   `gain_exp(amount)`:
        *   `self.exp += amount`.
        *   While `self.level < 100` and `self.exp >= 100 * self.level`:
            *   `self.exp -= 100 * self.level`.
            *   `self.level_up()`.
        *   *Wait*, the `level_up` docstring says "return to zero experience points". But `gain_exp` says "experience that overflows should be used".
        *   If `level_up` resets exp to 0, then `gain_exp` cannot handle overflow using `level_up`.
        *   Let's look at the `level_up` docstring again: "Level up the character and return to zero experience points".
        *   Let's look at the `gain_exp` docstring again: "The experience that overflows should be used to calculate the next leve up untill exhausts".
        *   Conflict: `level_up` resets exp to 0, but `gain_exp` wants to keep overflow.
        *   Resolution: `level_up` is likely a helper method. If called directly, it resets exp. If called via `gain_exp`, the logic in `gain_exp` handles the subtraction. However, the `level_up` docstring explicitly says "return to zero experience points".
        *   Actually, if `level_up` is called, it should probably just increment stats. The "return to zero experience points" part in `level_up` might be a simplified description or meant for when it's called in isolation.
        *   Let's re-read: `gain_exp` says "level_up when the exp has reached...".
        *   If I implement `level_up` to set `self.exp = 0`, then `gain_exp`'s overflow logic is destroyed.
        *   Correct approach: `level_up` should handle the stat increases. The experience management should happen in `gain_exp`. But the prompt says "Complete every method according to its docstring".
        *   Docstring `level_up`: "Level up the character and return to zero experience points".
        *   Docstring `gain_exp`: "The experience that overflows should be used to calculate the next leve up untill exhausts".
        *   If I call `self.level_up()` inside `gain_exp`, and `level_up` sets `exp = 0`, the overflow is lost.
        *   Maybe `level_up` should only set `exp = 0` if it's called independently? No, that's messy.
        *   Maybe `level_up` doesn't set `exp = 0` but the docstring says it does?
        *   Let's look at the `gain_exp` example: `gain_exp(1100)` for level 1.
            *   Level 1 needs 100 exp.
            *   1100 - 100 = 1000. Level 2.
            *   Level 2 needs 200 exp.
            *   1000 - 200 = 800. Level 3.
            *   Level 3 needs 300 exp.
            *   800 - 300 = 500. Level 4.
            *   Level 4 needs 400 exp.
            *   500 - 400 = 100. Level 5.
            *   Level 5 needs 500 exp.
            *   100 < 500. Stop.
            *   Final: Level 5, Exp 100.
        *   This matches the example: `player_1.exp` is 100, `player_1.level` is 5.
        *   So, `gain_exp` must handle the subtraction. If `level_up` sets `exp = 0`, it will break this.
        *   Wait, if `level_up` is called *after* the subtraction in `gain_exp`, and `level_up` sets `exp = 0`, it still breaks.
        *   Conclusion: The `level_up` docstring "return to zero experience points" is likely a description of the *effect* of leveling up in a general sense, but for the overflow logic to work, `level_up` should probably not unconditionally set `exp = 0` if we want to support the `gain_exp` overflow.
        *   *However*, the prompt says "Complete every method according to its docstring".
        *   Let's try this: `level_up` sets `self.exp = 0`. In `gain_exp`, I calculate how many levels are gained, then update the level and stats, and finally set the remaining exp.
        *   But `gain_exp` says "level_up when...". This implies calling the `level_up` method.
        *   If I call `level_up()` inside `gain_exp`, and `level_up` sets `exp = 0`, I can't use the overflow.
        *   Let's re-read `level_up` again: "Level up the character and return to zero experience points".
        *   Maybe `level_up` is intended to be called when you have *exactly* enough exp? No.
        *   Let's look at the `level_up` example: `player_1.level_up()` -> `(2, 120, 15, 8)`. It doesn't show the exp, but the docstring says it returns to zero.
        *   Let's look at `gain_exp` again. If I implement `gain_exp` like this:
            ```python
            self.exp += amount
            while self.level < 100 and self.exp >= 100 * self.level:
                self.exp -= 100 * self.level
                self.level_up()
            ```
            And `level_up` does `self.exp = 0`, then `self.exp` becomes 0 every time.
        *   What if `level_up` only sets `exp = 0` if it's called *directly*? No, that's not how methods work.
        *   What if `level_up` doesn't set `exp = 0` and I just ignore that part of the docstring? No, I should follow it.
        *   What if `gain_exp` doesn't call `level_up()` but implements the logic? The docstring says "level_up when...".
        *   Wait! If `level_up` is a method that increases stats, and `gain_exp` is the one managing the experience pool, maybe `level_up` should only be called when the threshold is hit, and the "return to zero" part of the `level_up` docstring is meant to be the *default* behavior when leveling up, but `gain_exp` overrides it by managing the subtraction?
        *   Actually, the most logical implementation that satisfies both:
            `level_up` increases stats and sets `exp = 0`.
            `gain_exp` adds exp, then while the condition is met, it calculates the overflow, calls `level_up`, and then *restores* the overflow.
            Or, more simply: `level_up` increases stats and sets `exp = 0`. `gain_exp` handles the loop and the subtraction, and calls `level_up` but then *overwrites* the `exp = 0` with the remaining balance.
            Actually, the simplest way: `level_up` does the stat increases and `self.exp = 0`. `gain_exp` does:
            ```python
            self.exp += amount
            while self.level < 100 and self.exp >= 100 * self.level:
                remaining_exp = self.exp - (100 * self.level)
                self.level_up()
                self.exp = remaining_exp
            ```
            This satisfies both docstrings. `level_up` resets exp to 0 (as requested), and `gain_exp` ensures overflow is preserved (as requested).

    *   `is_alive()`:
        *   `return self.hp > 0`.

    *   `attack(other_character)`:
        *   `damage = self.attack_power - other_character.defense`
        *   `if damage < 0: damage = 0`
        *   `other_character.hp -= damage`

    *   `heal()`:
        *   `self.hp = min(100, self.hp + 10)`
        *   `return self.hp`

    *   `level_up()`:
        *   `if self.level >= 100: return (self.level, self.hp, self.attack_power, self.defense)`
        *   `self.level += 1`
        *   `self.hp += 20`
        *   `self.attack_power += 5`
        *   `self.defense += 5`
        *   `self.exp = 0`
        *   `return (self.level, self.hp, self.attack_power, self.defense)`

    *   `gain_exp(amount)`:
        *   `self.exp += amount`
        *   `while self.level < 100 and self.exp >= 100 * self.level:`
            *   `overflow = self.exp - (100 * self.level)`
            *   `self.level_up()`
            *   `self.exp = overflow`

    *   `attack`: `player_1(10, 3)`, `player_2(7, 2)`. `10 - 2 = 8`. `100 - 8 = 92`. Correct.
    *   `heal`: `93 + 10 = 103` -> `100`. Correct.
    *   `gain_exp`: `1100` exp, level 1.
        *   `exp = 1100`. `1100 >= 100*1`. `overflow = 1000`. `level_up()` (lvl 2, exp 0). `exp = 1000`.
        *   `1000 >= 100*2`. `overflow = 800`. `level_up()` (lvl 3, exp 0). `exp = 800`.
        *   `800 >= 100*3`. `overflow = 500`. `level_up()` (lvl 4, exp 0). `exp = 500`.
        *   `500 >= 100*4`. `overflow = 100`. `level_up()` (lvl 5, exp 0). `exp = 100`.
        *   `100 >= 100*5` is False.
        *   Final: Level 5, Exp 100. Correct.
    *   `level_up`: `(1, 100, 10, 3)` -> `(2, 120, 15, 8)`. Correct.
    *   `is_alive`: `100 > 0` -> `True`. Correct.

    *   PEP 8: Use 4 spaces, clear names, etc.
    *   Short methods: Yes.
    *   No deep nesting: Yes.
    *   No unused variables: Yes.

    *   `attack(self, other_character)`: The docstring says `:param other_character: str`. This is almost certainly a typo in the provided docstring, as the example shows `player_1.attack(player_2)` where `player_2` is an `RPGCharacter` instance. I will treat it as an `RPGCharacter` instance.
    *   `level_up` max level: "max level is 100". I should ensure it doesn't exceed 100.

    *   `level_up` returns a tuple.
    *   `heal` returns an int.
    *   `is_alive` returns a bool.
    *   `attack` and `gain_exp` return nothing.

    *   `attack`: `damage = max(0, self.attack_power - other_character.defense)`
    *   `heal`: `self.hp = min(100, self.hp + 10)`
    *   `gain_exp`: loop with `self.level < 100` and `self.exp >= 100 * self.level`.
    *   `level_up`: check `self.level < 100`, increment, update stats, set `exp = 0`.

    Wait, if `level_up` is called when `self.level` is already 100, it shouldn't increase. The docstring says "max level is 100".

    One detail: `gain_exp` says "level_up when the exp has reached the values that is 100 times the current level".
    If level is 1, threshold is 100.
    If level is 2, threshold is 200.
    This is what I implemented.

    Let's double check the `level_up` return value: `(2, 120, 15, 8)`.
    My logic: `level` 1->2, `hp` 100->120, `attack` 10->15, `defense` 3->8. Matches.

    One final check on `attack`:
    `player_1 = RPGCharacter('player 1', 100, 10, 3)`
    `player_2 = RPGCharacter('player 2', 100, 7, 2)`
    `player_1.attack(player_2)`
    `player_2.hp` should be `100 - (10 - 2) = 92`. Correct.

    Wait, the `attack` docstring says `:param other_character: str`. I'll ignore the `str` type hint because the example clearly passes an object.

    ```python
    def level_up(self):
        if self.level >= 100:
            return (self.level, self.hp, self.attack_power, self.defense)
        
        self.level += 1
        self.hp += 20
        self.attack_power += 5
        self.defense += 5
        self.exp = 0
        return (self.level, self.hp, self.attack_power, self.defense)
    ```

    And `gain_exp`:
    ```python
    def gain_exp(self, amount):
        self.exp += amount
        while self.level < 100 and self.exp >= 100 * self.level:
            overflow = self.exp - (100 * self.level)
            self.level_up()
            self.exp = overflow
    ```
    This looks solid.

    Wait, one more thing. `heal` says "max hp is 100". But `level_up` increases hp by 20. If a character levels up, their hp becomes 120. Does the "max hp is 100" in `heal` apply to the *current* max hp or a *hard cap* of 100?
    Docstring: "Heal the character with 10 hp and the max hp is 100."
    This sounds like a hard cap of 100. But if `level_up` increases hp to 120, 140, etc., a hard cap of 100 for healing is strange.
    However, usually, in these coding challenges, you follow the docstring literally.
    "max hp is 100" -> `self.hp = min(100, self.hp + 10)`.
    If the character has 120 hp from leveling up, `heal()` would actually *reduce* their hp to 100? That's unlikely.
    More likely: "the max hp is 100" refers to the initial max hp, or it's a poorly worded way of saying "don't heal beyond the character's maximum health".
    But the character doesn't have a `max_hp` attribute.
    Let's look at the `heal` example: `player_1 = RPGCharacter('player 1', 93, 10, 3)`. `player_1.heal()` returns `100`.
    If I use `min(100, self.hp + 10)`, it works for the example.
    If I use a dynamic max hp, I'd need to track it.
    Given the constraints and the specific wording "the max hp is 100", I will use 100 as the cap for the `heal` method. If the user levels up and gets 120 hp, `heal` will cap it at 100. It's weird, but it's what the docstring says.
    Actually, looking at it again: "Heal the character with 10 hp and the max hp is 100."
    This could be interpreted as: "The character's maximum health is 100 (initially), and healing cannot exceed this."
    But `level_up` increases hp.
    Let's consider if `hp` in `__init__` is the *current* hp or *max* hp.
    `__init__(self, name, hp, ...)`
    Usually, `hp` is current health.
    If I assume the max hp increases by 20 each level, I'd need a `self.max_hp` attribute.
    But the prompt doesn't mention `max_hp`.
    Let's stick to the literal interpretation: `min(100, self.hp + 10)`.

    Wait, if `level_up` increases `hp` by 20, and `hp` is the only health attribute, then `hp` is acting as both current and max health (or just current health).
    If `player_1` starts with 100 hp and levels up, they have 120 hp.
    If they then take damage and have 90 hp, `heal()` should probably bring them back to 120, not 100.
    But the docstring says "the max hp is 100".
    This is a contradiction.
    Let's re-read: "Heal the character with 10 hp and the max hp is 100."
    Maybe it means "the max hp [for this specific heal operation] is 100"? No.
    Maybe it means "the character's max hp is 100" (and the `level_up` hp increase is just a bonus to current hp)?
    Let's try to find a way to make it make sense.
    If I use `self.hp = min(100, self.hp + 10)`, it's safe and follows the text.
    If I use a dynamic max, I'm guessing.
    I'll stick to `min(100, self.hp + 10)`.

    One more check on `gain_exp`:
    `player_1.gain_exp(1100)`
    Lvl 1: 1100 exp. Threshold 100.
    Lvl 2: 1000 exp. Threshold 200.
    Lvl 3: 800 exp. Threshold 300.
    Lvl 4: 500 exp. Threshold 400.
    Lvl 5: 100 exp. Threshold 500.
    Stop.
    Result: Level 5, Exp 100.
    This matches the example perfectly.

    Final structure:
    ```python
    class RPGCharacter:
        def __init__(self, name, hp, attack_power, defense, level=1):
            ...
        def attack(self, other_character):
            ...
        def heal(self):
            ...
        def gain_exp(self, amount):
            ...
        def level_up(self):
            ...
        def is_alive(self):
            ...
    ```

    Wait, the `attack` method: `other_character` is passed as an argument. The docstring says `:param other_character: str`. But the example shows `player_1.attack(player_2)`. I will assume `other_character` is an instance of `RPGCharacter`.

    One last look at `level_up`: "return to zero experience points".
    If I call `level_up()` from `gain_exp`, and `level_up` sets `exp = 0`, I must restore the overflow.
    ```python
    def gain_exp(self, amount):
        self.exp += amount
        while self.level < 100 and self.exp >= 100 * self.level:
            overflow = self.exp - (100 * self.level)
            self.level_up()
            self.exp = overflow
    ```
    This is the most robust way to satisfy both docstrings.

    Wait, `level_up` return value: `(2, 120, 15, 8)`.
    My `level_up` returns `(self.level, self.hp, self.attack_power, self.defense)`.
    For `player_1 = RPGCharacter('player 1', 100, 10, 3)`, `level_up()`:
    `self.level` becomes 2.
    `self.hp` becomes 120.
    `self.attack_power` becomes 15.
    `self.defense` becomes 8.
    Returns `(2, 120, 15, 8)`. Perfect.</thought>```python
class RPGCharacter:
    """
    The class represents a role-playing game character, which allows to attack other characters, 
    heal, gain experience, level up, and check if the character is alive.
    """

    def __init__(self, name, hp, attack_power, defense, level=1):
        """
        Initialize an RPG character object.
        :param name: str, the name of the character.
        :param hp: int, The health points of the character.
        :param attack_power: int, the attack power of the character.
        :param defense: int, the defense points of the character.
        :param level: int, the level of the character. Default is 1.
        """
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.level = level
        self.exp = 0

    def attack(self, other_character):
        """
        Attack another character. The damage caused needs to offset the defense value.
        :param other_character: RPGCharacter, The character being attacked.
        >>> player_1 = RPGCharacter('player 1', 100, 10, 3)
        >>> player_2 = RPGCharacter('player 2', 100, 7, 2)
        >>> player_1.attack(player_2)
        >>> player_2.hp
        92
        """
        damage = self.attack_power - other_character.defense
        if damage > 0:
            other_character.hp -= damage

    def heal(self):
        """
        Heal the character with 10 hp and the max hp is 100.
        :return: int, the current health points after healing.
        >>> player_1 = RPGCharacter('player 1', 93, 10, 3)
        >>> player_1.heal()
        100
        """
        self.hp = min(100, self.hp + 10)
        return self.hp

    def gain_exp(self, amount):
        """
        Gain experience points for the character and level_up when the exp has reached 
        the values that is 100 times the current level.
        The experience that overflows should be used to calculate the next level up until exhausts.
        :param amount: int, the amount of experience points to gain.
        >>> player_1 = RPGCharacter('player 1', 100, 10, 3)
        >>> player_1.gain_exp(1100)
        >>> player_1.exp
        100
        >>> player_1.level
        5
        """
        self.exp += amount
        while self.level < 100 and self.exp >= 100 * self.level:
            overflow = self.exp - (100 * self.level)
            self.level_up()
            self.exp = overflow

    def level_up(self):
        """
        Level up the character and return to zero experience points, increase hp by 20 points, 
        attack power and defense points by 5 points.
        max level is 100
        :return: tuple[int, int, int, int], the new level, health points, attack power, 
        and defense points after leveling up.
        >>> player_1 = RPGCharacter('player 1', 100, 10, 3)
        >>> player_1.level_up()
        (2, 120, 15, 8)
        """
        if self.level < 100:
            self.level += 1
            self.hp += 20
            self.attack_power += 5
            self.defense += 5
            self.exp = 0
        
        return (self.level, self.hp, self.attack_power, self.defense)

    def is_alive(self):
        """
        Check if player is alive.
        :return: True if the hp is larger than 0, or False otherwise.
        >>> player_1 = RPGCharacter('player 1', 100, 10, 3)
        >>> player_1.is_alive()
        True
        """
        return self.hp > 0
```