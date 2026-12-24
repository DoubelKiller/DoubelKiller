#!/bin/sh
# Run from any directory with a local clone of the public team repository.
# The build reads the three revisions pinned in the case study.
set -eu
source_dir=${1:-.}
git -C "$source_dir" rev-parse --git-dir >/dev/null
(
set -eu
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/Inc" "$work/Src"
ref=5bfd8845b37bf1ec0cad4b2dcca16004a9515e5a
for file in Inc/collision.h Inc/LED.h Inc/enemies.h Inc/asteroid.h \
            Inc/ansi.h Inc/game.h Inc/player.h Inc/bullet.h \
            Inc/collision.c Inc/LED.c Src/asteroid.c; do
    git -C "$source_dir" show "$ref:$file" > "$work/$file"
done
git -C "$source_dir" show 3063ab7325978ce543a8a523e1a5908476f6ee7f:Src/asteroid.c > "$work/3063ab7.c"
git -C "$source_dir" show 56fd64b72475d814fec183326fd3e34097cac16b:Src/asteroid.c > "$work/56fd64b.c"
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
