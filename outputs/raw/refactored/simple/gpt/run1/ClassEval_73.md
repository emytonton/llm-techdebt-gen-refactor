```python
class RPGCharacter:
    """
    Represents a role-playing game character with attributes for combat, progression, and survival.

    The character can attack others, heal, gain experience, level up, and check vitality.
    All mechanics follow deterministic rules with defined caps and scaling.
    """

    # Class constants to eliminate magic numbers and centralize configuration
    MAX_HP = 100
    HEAL_AMOUNT = 10
    BASE_EXP_PER_LEVEL = 100
    MAX_LEVEL = 100
    HP_GAIN_PER_LEVEL = 20
    ATTACK_GAIN_PER_LEVEL = 5
    DEFENSE_GAIN_PER_LEVEL = 5

    def __init__(self, name: str, hp: int, attack_power: int, defense: int, level: int = 1):
        """
        Initialize an RPG character.

        :param name: The character's name.
        :param hp: Initial health points (capped at MAX_HP).
        :param attack_power: Base attack power.
        :param defense: Base defense points.
        :param level: Starting level (default 1, capped at MAX_LEVEL).
        """
        self.name = name
        self.hp = min(hp, self.MAX_HP)
        self.attack_power = attack_power
        self.defense = defense
        self.level = min(level, self.MAX_LEVEL)
        self.exp = 0

    def attack(self, other_character: "RPGCharacter") -> None:
        """
        Attack another character, dealing damage after accounting for their defense.

        Damage is calculated as max(0, attacker's attack_power - defender's defense).
        The defender's HP is reduced by the damage amount (can go below 0).

        :param other_character: The target character to attack.
        >>> player_1 = RPGCharacter('player 1', 100, 10, 3)
        >>> player_2 = RPGCharacter('player 2', 100, 7, 2)
        >>> player_1.attack(player_2)
        >>> player_2.hp
        92
        """
        damage = max(0, self.attack_power - other_character.defense)
        other_character.hp -= damage

    def heal(self) -> int:
        """
        Heal the character by HEAL_AMOUNT HP, up to MAX_HP.

        :return: The character's current HP after healing.
        >>> player_1 = RPGCharacter('player 1', 93, 10, 3)
        >>> player_1.heal()
        100
        """
        self.hp = min(self.MAX_HP, self.hp + self.HEAL_AMOUNT)
        return self.hp

    def gain_exp(self, amount: int) -> None:
        """
        Grant experience points and process level ups until exp is insufficient for next level.

        Each level requires (BASE_EXP_PER_LEVEL * current_level) exp.
        Overflow exp carries over to the next level requirement.
        Leveling up stops at MAX_LEVEL.

        :param amount: Experience points to add (must be non-negative).
        >>> player_1 = RPGCharacter('player 1', 100, 10, 3)
        >>> player_1.gain_exp(1100)
        >>> player_1.exp
        100
        >>> player_1.level
        5
        """
        if amount < 0:
            raise ValueError("Experience amount cannot be negative")

        self.exp += amount
        while self._can_level_up():
            self._level_up_internal()

    def _can_level_up(self) -> bool:
        """Check if character has enough exp to level up and hasn't reached max level."""
        return self.level < self.MAX_LEVEL and self.exp >= self._exp_required_for_next_level()

    def _exp_required_for_next_level(self) -> int:
        """Calculate exp required to reach the next level from current level."""
        return self.BASE_EXP_PER_LEVEL * self.level

    def _level_up_internal(self) -> None:
        """
        Perform a single level up: consume required exp, increase level and stats.

        This internal method does not reset exp to zero; it only deducts the required amount.
        The public level_up() method handles the full reset for manual level ups.
        """
        required_exp = self._exp_required_for_next_level()
        self.exp -= required_exp
        self.level += 1
        self.hp += self.HP_GAIN_PER_LEVEL
        self.attack_power += self.ATTACK_GAIN_PER_LEVEL
        self.defense += self.DEFENSE_GAIN_PER_LEVEL

    def level_up(self) -> tuple[int, int, int, int]:
        """
        Manually level up the character if below MAX_LEVEL.

        Resets experience to 0, increases level by 1, and boosts stats.
        If already at MAX_LEVEL, returns current stats without changes.

        :return: Tuple of (new_level, new_hp, new_attack_power, new_defense).
        >>> player_1 = RPGCharacter('player 1', 100, 10, 3)
        >>> player_1.level_up()
        (2, 120, 15, 8)
        """
        if self.level >= self.MAX_LEVEL:
            return (self.level, self.hp, self.attack_power, self.defense)

        self.level += 1
        self.hp += self.HP_GAIN_PER_LEVEL
        self.attack_power += self.ATTACK_GAIN_PER_LEVEL
        self.defense += self.DEFENSE_GAIN_PER_LEVEL
        self.exp = 0
        return (self.level, self.hp, self.attack_power, self.defense)

    def is_alive(self) -> bool:
        """
        Check if the character is alive (HP > 0).

        :return: True if HP is positive, False otherwise.
        >>> player_1 = RPGCharacter('player 1', 100, 10, 3)
        >>> player_1.is_alive()
        True
        """
        return self.hp > 0
```