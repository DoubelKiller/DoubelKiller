# Space Adventures

**[Eduard Lych](https://github.com/DoubelKiller/DoubelKiller/blob/main/README.md) · Embedded C · Technical University of Denmark · DTU 30010 · January 2024**

Our team built a bare-metal arcade game for the [NUCLEO-F302R8](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/STM32F302R8TX_FLASH.ld#L5-L7). Players steer a ship and fire at enemies. The STM32 runs the game and draws the playfield on a serial terminal. A separate LCD shows the player’s status.

I wrote the asteroid module, packed five digital joystick signals into a single byte and built the menus. I moved asteroid replacement out of the screen-boundary check so a collision could free a slot for reuse.

**Result.** In a controlled host test, two hits destroyed one of three asteroids. After one update, my first version had **two active asteroids**. The revision restored **all three** and left the power-up at the destroyed asteroid’s coordinates. The same collision code ran in both tests.

[Team repository](https://github.com/mammuen/space-invaders) · [Reviewed revision, 19 January 2024](https://github.com/mammuen/space-invaders/tree/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a) · [Respawn change](https://github.com/mammuen/space-invaders/commit/56fd64b72475d814fec183326fd3e34097cac16b)

[Standalone regression test](../checks/space-adventures.sh) · [GitHub Actions](https://github.com/DoubelKiller/DoubelKiller/actions/workflows/ci.yml)

To compare the two revisions with GCC from the root of this portfolio, run

```sh
git clone https://github.com/mammuen/space-invaders.git
sh checks/space-adventures.sh space-invaders
```

## How the firmware works

The [main loop](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/main.c#L144-L228) updates and draws objects, reads controls and processes collisions. The timer interrupt only clears the update flag and increments a shared counter. The foreground code decides when to do the work.

```mermaid
flowchart TD
    G["Five digital GPIO inputs"] --> M["Menu navigation"]
    M --> F["Foreground loop on STM32F302R8"]
    A["ADC1 axes and two GPIO buttons"] --> F
    T["TIM15 interrupt"] --> C["Shared counter"]
    C --> F
    F --> U["USART2 to ANSI terminal"]
    F --> S["SPI2 status LCD and RGB LED"]
    F --> P["TIM2 speaker and flash high score"]
```

| Interface | Role in the team firmware |
| --- | --- |
| [GPIO menu controls](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Inc/LED.c#L10-L19) | Five switches feed `readJoystick()`. Up and down change the highlighted item. Centre confirms it. |
| [ADC1 and buttons](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Inc/joystick.c#L88-L159) | During play, the separate `readjoystick()` routine requests channels 9 and 8. Readings below 1500 or above 2500 set direction bits. PC10 and PC12 supply button changes. |
| [USART2](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/30010_io.c#L20-L49) | The game sends ANSI cursor commands and characters to a [200 × 50 terminal at a requested 1,000,000 baud](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/main.c#L38-L79). Transmit waits for the UART. Receive uses an interrupt. |
| [SPI2](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/30010_io.c#L132-L187) and [RGB LED](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Inc/LED.c#L23-L60) | The LCD driver transfers four 128-byte pages. The [status display](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Inc/LCDdisplay.c#L29-L73) reports health, ammunition, score and power-ups. LED colour also reflects health. |
| [TIM2](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/speaker.c#L13-L58) and [flash](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Inc/flash.c#L13-L31) | Channel 3 drives the speaker on PB10 using PWM. At game over, the firmware [writes a new high score](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/main.c#L115-L122) as a 16-bit value. |

**Timing.** The [clock setup](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/system_stm32f30x.c#L308-L339) and [TIM15 registers](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/timer.c#L12-L25) imply a nominal 64 MHz / (640 × 1,000) = 100 Hz interrupt rate. The [interrupt handler](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/main.c#L22-L27) increments the counter. The loop checks even counts for player motion and gravity, and multiples of 100 for asteroid updates. Polling can see the same count twice or skip one. A measured frame rate would require a timing trace on the board.

## Why an asteroid could disappear for the rest of a round

My [initial module](https://github.com/mammuen/space-invaders/commit/3063ab7325978ce543a8a523e1a5908476f6ee7f) stored an asteroid’s position, size and health together. I separated initialisation, updates and drawing. The game allocates three slots at the start of a round. In the first version, only live asteroids that reached the screen boundary could respawn. A collision could set health to zero before that check, leaving the slot inactive.

In [the revision](https://github.com/mammuen/space-invaders/commit/56fd64b72475d814fec183326fd3e34097cac16b), I made zero health the trigger for replacement. The [team collision handler](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Inc/collision.c#L116-L159) can now leave a power-up at the old coordinates and let the next update reuse the slot. The [final asteroid source](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/asteroid.c#L50-L86) is byte-for-byte identical to that revision.

```mermaid
flowchart TD
    A["Live slot with positive health"] -->|"y > -3"| B["Move up one row"]
    B --> A
    A -->|"y ≤ -3 or a lethal hit"| I["Inactive slot with zero health"]
    I -->|"Next asteroid update"| R["Pick position and size"]
    R --> D{"Any other live anchor closer than 10 cells?"}
    D -->|"Yes"| R
    D -->|"No"| H["Reuse slot with health 2"]
    H --> A
```

### How the spacing check works

I compared squared distances between the top-left cells of the squares. The code rejects a candidate when `dx*dx + dy*dy < 100`. It skips the current slot and inactive neighbours. Each candidate requires at most two peer comparisons for three slots and no square root. The retry loop has no fixed upper bound.

The [renderer](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/asteroid.c#L88-L105) fills squares four to eight cells wide. Two such squares can only share a cell if both offsets are at most seven cells. That puts their squared distance at **98 or less**. The test therefore rejects all overlapping placements and some harmless ones. It only checks the positions at placement time.

| Candidate relative to a live anchor at (70, 60) | Squared distance | Decision |
| --- | ---: | --- |
| (77, 67), offset (7, 7) | 49 + 49 = 98 | Reject. Two 8 × 8 squares would share one cell. |
| (76, 68), offset (6, 8) | 36 + 64 = 100 | Accept. The second square starts on the next free row. |

### What the host test showed

The test linked each version of `asteroid.c` to the same January 19 collision module. It used two successive bullet hits, a fixed sequence of candidate positions and a stub for terminal cursor movement.

| Source under test | Health after hits | Active slots after one update |
| --- | --- | --- |
| [Initial implementation](https://github.com/mammuen/space-invaders/commit/3063ab7325978ce543a8a523e1a5908476f6ee7f) | 2 → 1 → 0 | 2 of 3 |
| [Revised implementation](https://github.com/mammuen/space-invaders/commit/56fd64b72475d814fec183326fd3e34097cac16b) | 2 → 1 → 0 | 3 of 3 |

The revised code rejected the first candidate and accepted the second. Separate checks confirmed that an inactive neighbour does not block placement and that a live asteroid at `y = -3` becomes inactive on one call and respawns on the next. The result describes module behaviour in a host test, with no board timing measurement.

## From GPIO pins to menu actions

I [read five GPIO inputs](https://github.com/mammuen/space-invaders/commit/61b6caa3e1f262f005f635401353f378ec552000), shifted their bits into distinct positions and combined them with bitwise OR. The original `readJoystick()` body survives in [the final digital input code](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Inc/LED.c#L10-L19). Its capital J distinguishes it from the ADC routine used during gameplay.

| Input | Up | Down | Left | Right | Centre |
| --- | --- | --- | --- | --- | --- |
| [GPIO pin](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Inc/LED.c#L230-L262) | PA4 | PB0 | PC1 | PC0 | PB5 |
| Mask | `0x08` | `0x02` | `0x04` | `0x01` | `0x10` |

I built the [first menu](https://github.com/mammuen/space-invaders/commit/255a51f3324eca59dfd0fb651caee265712415a1), added [difficulty navigation and Back](https://github.com/mammuen/space-invaders/commit/1196b85a023201dc7f41aa7e9c2c83df12fc35bb), then implemented [Help and Game Over](https://github.com/mammuen/space-invaders/commit/278e9034e5f943c87191610a88186a81ae69aa86). I passed the player record to the [end screen](https://github.com/mammuen/space-invaders/commit/2720d77ad2d463e74224d8505ee77bce8d4e2fe2) so it could print the score for that round.

**Input check.** All 32 combinations of the five simulated GPIO inputs produced the expected mask. A separate review of the [menu condition](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/menu.c#L373-L410) found an edge case. Up and Right produce `0x09`, which satisfies `input > 8` even though Centre is clear. I would test the Centre bit explicitly and trigger only on a new press.

**Integration check.** The [difficulty menu](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/menu.c#L262-L315) returns 1, 2 or 3. In the reviewed version, `selectMenu()` discards that value and returns zero, so [the initial start path](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/Src/main.c#L127-L140) defaults to 3. I would pass the choice back to the main loop and test each route through to enemy initialisation.

## Who built what

| Contributor | Selected work supported by the commit history |
| --- | --- |
| **Eduard Lych · [@DoubelKiller](https://github.com/DoubelKiller)** | [Digital input](https://github.com/mammuen/space-invaders/commit/61b6caa3e1f262f005f635401353f378ec552000), [menu navigation](https://github.com/mammuen/space-invaders/commit/1196b85a023201dc7f41aa7e9c2c83df12fc35bb), [asteroid lifecycle and rendering](https://github.com/mammuen/space-invaders/commit/3063ab7325978ce543a8a523e1a5908476f6ee7f), [respawn and spacing](https://github.com/mammuen/space-invaders/commit/56fd64b72475d814fec183326fd3e34097cac16b), [round score](https://github.com/mammuen/space-invaders/commit/2720d77ad2d463e74224d8505ee77bce8d4e2fe2). |
| [@mammuen](https://github.com/mammuen) | [Player module and movement](https://github.com/mammuen/space-invaders/commit/9b12b1fa85969b92499150b5127c446a68f535f7) and [starfield rendering](https://github.com/mammuen/space-invaders/commit/4b5249b3bb5b38c9df148e2721e6d3e37f37f2e1). |
| [@markuskjeldsen](https://github.com/markuskjeldsen) | [TIM15 setup](https://github.com/mammuen/space-invaders/commit/c057446f46f40b93e579d9de5e3fa33b64c9098e), [LCD status](https://github.com/mammuen/space-invaders/commit/c2aa7ef7d22cb41a17a8c545eb972fc137f4081a), [ADC controls and collision handling](https://github.com/mammuen/space-invaders/commit/9109ad7405454c72669b2102aeb6f0ae1cbcf9f2), [power-up placement](https://github.com/mammuen/space-invaders/commit/11519436f2ecdaaea8905ca94bfa78d472af9afe), [replay difficulty](https://github.com/mammuen/space-invaders/commit/7b4b47cf5e46d26f5fe6eed5cd3df6e20f1ce805) and [flash high score](https://github.com/mammuen/space-invaders/commit/d621a2fd3139cab754104f514112c067f5710cee). |

**Next engineering step.** With [16 KiB of RAM](https://github.com/mammuen/space-invaders/blob/5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a/STM32F302R8TX_FLASH.ld#L37-L41) and a known three-slot requirement, I would allocate the asteroid array once, reset it between rounds and defer a spawn after a fixed retry budget. That would bound the work per update and avoid allocating a new array on each restart.

<details>
<summary>Reproduce the host checks with Git and GCC</summary>

These checks were prepared for this retrospective. They exercise selected C functions with simulated inputs. The original coursework repository is unchanged. The commands below run in a POSIX shell from a full checkout of the [team repository](https://github.com/mammuen/space-invaders). They extract the required files to a new temporary directory. The host compiler used for the results was GCC 14.2.0 on Linux.

```sh
(
set -eu
work=$(mktemp -d)
echo "Temporary directory $work" >&2
mkdir -p "$work/Inc" "$work/Src"
ref=5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a
for file in Inc/collision.h Inc/LED.h Inc/enemies.h Inc/asteroid.h \
            Inc/ansi.h Inc/game.h Inc/player.h Inc/bullet.h \
            Inc/collision.c Inc/LED.c Src/asteroid.c; do
    git show "$ref:$file" > "$work/$file"
done
git show 3063ab7325978ce543a8a523e1a5908476f6ee7f:Src/asteroid.c > "$work/3063ab7.c"
git show 56fd64b72475d814fec183326fd3e34097cac16b:Src/asteroid.c > "$work/56fd64b.c"
cd "$work"
cat > Inc/stm32f30x.h <<'END_C'
#ifndef MOCK_F3
#define MOCK_F3
typedef struct { unsigned IDR, ODR, OTYPER, MODER, OSPEEDR, PUPDR; } Port;
typedef struct { unsigned AHBENR; } Clock;
extern Port a, b, c;
extern Clock clk;
#define GPIOA (&a)
#define GPIOB (&b)
#define GPIOC (&c)
#define RCC (&clk)
#define RCC_AHBPeriph_GPIOA 1u
#define RCC_AHBPeriph_GPIOB 2u
#define RCC_AHBPeriph_GPIOC 4u
#endif
END_C

cat > checks.c <<'END_C'
#include "collision.h"
#include "LED.h"
#include <assert.h>

Port a, b, c;
Clock clk;
void gotoxy(uint8_t x, uint8_t y) { (void)x; (void)y; }
static int cursor;
int sample(void) {
    // Candidate anchors (77,67), (76,68), (99,90), all of size 8.
    static const int values[] = {18,12,4, 17,13,4, 40,35,4};
    assert(cursor < 9);
    return values[cursor++];
}
int main(void) {
    Asteroid rocks[3] = {{14,16,6,2}, {70,60,8,2}, {105,30,4,2}};
    Bullet shots[8] = {0};
    Powerup p = {0};
    for (int hit = 0; hit < 2; ++hit) {
        shots[0] = (Bullet){.x=17u<<16, .y=19u<<16, .health=1};
        assert(BulletAsteroidcollision(shots, rocks, &p) == 1);
        assert(rocks[0].health == 1-hit && shots[0].health == 0);
        assert(p.health == hit);
    }
    assert(p.x == 14 && p.y == 16);
    updateAsteroid(rocks, 3);
    printf("After two hits and one update: %d active slots\n",
           (rocks[0].health>0)+(rocks[1].health>0)+(rocks[2].health>0));
    assert(rocks[1].y == 59 && rocks[2].y == 29);
    if (EARLY) {
        assert(rocks[0].health == 0 && cursor == 0);
        return 0;
    }
    assert(rocks[0].health == 2 && rocks[0].size == 8);
    assert(cursor == 6 && rocks[0].x == 76 && rocks[0].y == 68);
    assert(p.x == 14 && p.y == 16 && p.health == 1);

    // Reuse a coordinate held only by an inactive peer.
    cursor = 0;
    Asteroid stale[3] = {{0}, {77,67,8,0}, {110,20,4,2}};
    updateAsteroid(stale, 3);
    assert(stale[0].x == 77 && stale[0].y == 67);
    assert(stale[1].x == 99 && stale[1].y == 90 && cursor == 9);

    // Expiration and reuse happen on separate calls.
    cursor = 0;
    Asteroid edge = {61,-3,4,2};
    updateAsteroid(&edge, 1);
    assert(edge.health == 0 && cursor == 0);
    updateAsteroid(&edge, 1);
    assert(edge.health == 2 && edge.x == 77 && edge.y == 67);
    puts("Spacing, inactive peer and boundary checks passed");

    for (unsigned m=0; m<32; ++m) {
        a.IDR = (m & 8) << 1;                   // PA4
        b.IDR = ((m & 2) >> 1) | ((m & 16) << 1); // PB0, PB5
        c.IDR = (m & 1) | ((m & 4) >> 1);       // PC0, PC1
        assert((unsigned char)readJoystick() == m);
    }
    puts("32 GPIO patterns passed");
}
END_C

cmp 56fd64b.c Src/asteroid.c
for revision in 3063ab7 56fd64b; do
    early=0
    if [ "$revision" = 3063ab7 ]; then early=1; fi
    gcc -std=c11 -O2 -IInc -Drand=sample -DEARLY=$early \
        "$revision.c" Inc/collision.c Inc/LED.c checks.c -o check
    echo "$revision"
    ./check
done
)
```

Expected output

```text
3063ab7
After two hits and one update: 2 active slots
56fd64b
After two hits and one update: 3 active slots
Spacing, inactive peer and boundary checks passed
32 GPIO patterns passed
```

</details>
