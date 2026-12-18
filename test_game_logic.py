import random
import unittest

from game_logic import Game, Body, WIDTH, HEIGHT, STEP


class GameLogicTests(unittest.TestCase):
    def new_game(self):
        return Game(rng=random.Random(42))

    def test_player_stays_in_bounds_and_decelerates(self):
        game=self.new_game()
        for _ in range(360):
            game.step(STEP,-1)
        self.assertEqual(game.player.x,0)
        self.assertEqual(game.velocity,0)
        for _ in range(10):
            game.step(STEP,1)
        self.assertGreater(game.velocity,0)
        for _ in range(60):
            game.step(STEP)
        self.assertEqual(game.velocity,0)
        for _ in range(360):
            game.step(STEP,1)
        self.assertEqual(game.player.x,WIDTH-game.player.width)

    def test_fire_rate(self):
        game=self.new_game()
        fired=sum(game.step(STEP,firing=True) for _ in range(60))
        self.assertEqual(fired,5)

    def test_spawn_timing(self):
        game=self.new_game()
        for _ in range(600):
            game.step(STEP)
        self.assertEqual(len(game.enemies),2)
        self.assertEqual(len(game.armies),1)

    def test_each_hit_scores_100(self):
        game=self.new_game()
        game.enemies=[Body(100,200,100,100),Body(400,200,100,100)]
        game.bullets=[Body(120,220,6,14),Body(420,220,6,14)]
        game.step(STEP)
        self.assertEqual(game.coins,200)
        self.assertFalse(game.enemies)
        self.assertFalse(game.bullets)

    def test_multiple_bullets_cannot_double_score(self):
        game=self.new_game()
        game.enemies=[Body(100,200,100,100)]
        game.bullets=[Body(120,220,6,14),Body(130,220,6,14)]
        game.step(STEP)
        self.assertEqual(game.coins,100)
        self.assertEqual(len(game.bullets),1)

    def test_enemy_collision_and_game_over(self):
        game=self.new_game()
        game.lives=1
        game.enemies=[Body(game.player.x,game.player.y,100,100)]
        game.step(STEP)
        self.assertEqual(game.lives,0)
        self.assertTrue(game.game_over)
        old=game.player.x
        self.assertFalse(game.step(STEP,1,True))
        self.assertEqual(game.player.x,old)

    def test_ally_grants_life_and_bullet_does_not_damage_ally(self):
        game=self.new_game()
        game.armies=[Body(100,200,100,100)]
        game.bullets=[Body(120,220,6,14)]
        game.step(STEP)
        self.assertEqual(len(game.armies),1)
        self.assertEqual(game.coins,0)
        game.armies[0].y=HEIGHT+1
        game.step(STEP)
        self.assertEqual(game.lives,6)
        self.assertFalse(game.armies)

    def test_bullet_removed_off_screen(self):
        game=self.new_game()
        game.bullets=[Body(10,-20,6,14,-420)]
        game.step(STEP)
        self.assertFalse(game.bullets)

    def test_difficulty_is_bounded(self):
        game=self.new_game()
        for _ in range(99):game.adjust_difficulty(1)
        self.assertEqual(game.enemy_bonus,180)
        for _ in range(99):game.adjust_difficulty(-1)
        self.assertEqual(game.enemy_bonus,0)


if __name__=="__main__":
    unittest.main()
