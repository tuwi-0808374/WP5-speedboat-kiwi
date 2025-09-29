import pytest
import pygame
import constants
from classes import level_manager

from classes.level_manager import LevelManager
from classes.level_block import LevelBlock, Difficulty


class TestLevelBlockManager:

    @pytest.fixture
    def setup(self):
        self.level_blocks = []
        for block in constants.LEVEL_BLOCK_LAYOUTS:
            new_block = LevelBlock(block["layout"], block["difficulty"])
            self.level_blocks.append(new_block)

        self.level_manager = LevelManager(self.level_blocks)

    def test_setup(self, setup):
        assert len(self.level_manager.level_blocks) > 0

    def test_if_level_block_contains_a_1(self, setup):
        """Check if the first level block contains as 1/rock"""
        layout = self.level_manager.level_blocks[0].layout
        has_rock = False
        for x in layout:
            for y in x:
                if y == 1:
                    has_rock = True
        assert has_rock

    def test_generate_race_way(self, setup):
        """Test if a raceway is generated."""
        race_way = self.level_manager.generate_race_way(4, difficulty=Difficulty.EASY)
        assert len(race_way) == 4


