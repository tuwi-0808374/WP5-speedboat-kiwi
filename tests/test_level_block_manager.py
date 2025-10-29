import pytest
import pygame
import constants
from classes import level_manager

from classes.level_manager import LevelManager
from classes.level_block import LevelBlock
from classes.enums import Difficulty


class TestLevelBlockManager:

    @pytest.fixture
    def setup(self):
        self.level_manager = LevelManager()

    def test_load_level_data(self, setup):
        """Check if level data are loaded correctly"""
        assert len(self.level_manager.level_data) > 0

    def test_if_level_block_contains_a_1(self, setup):
        """Check if the first level block contains as 1/rock"""
        layout = self.level_manager.level_data[0].layout
        has_rock = False
        for x in layout:
            for y in x:
                if y == 1:
                    has_rock = True
        assert has_rock, "The level block should have 1 or more rocks."

    def test_generate_race_way(self, setup):
        """Test if a raceway is generated."""
        length_of_middle = 4
        new_race_way = self.level_manager.create_race_way(length_of_middle, Difficulty.EASY)
        expected_result = length_of_middle + 2
        assert len(new_race_way.level_blocks) == expected_result, "Result is 6 because 4 raceway blocks plus the start and finish block"

    def test_is_start_block_valid(self, setup):
        """Test if a start block is valid."""
        new_race_way = self.level_manager.create_race_way(123, Difficulty.NORMAL)
        expected_result = 1 + 2 + 3 + 4 + 5
        sum_of_start_position = 0
        for x in new_race_way.level_blocks[0].layout:
            for y in x:
                if y > 0:
                    sum_of_start_position = sum_of_start_position + y

        assert expected_result == sum_of_start_position, "Block is valid because it contains int values of 1, 2, 3, 4, 5"

    def test_is_test_failed(self, setup):
        """Test if a test is failed."""
        new_race_way = self.level_manager.create_race_way(123, None)
        expected_result = None
        assert expected_result == new_race_way, "result should be None because no diffculty is given"

    def test_if_hard_race_way_has_hard_block(self, setup):
        """Test if hard race way has hard block."""
        new_race_way = self.level_manager.create_race_way(123, Difficulty.HARD)
        found_hard_block = False
        for block in new_race_way.level_blocks:
            if block.difficulty == Difficulty.HARD:
                found_hard_block = True
                break
        assert found_hard_block, "The hard race way should have hard block"

    def test_if_normal_race_way_has_NOT_hard_block(self, setup):
        """Test if normal raceway has not a hard block"""
        new_race_way = self.level_manager.create_race_way(123, Difficulty.NORMAL)
        found_hard_block = False
        for block in new_race_way.level_blocks:
            if block.difficulty == Difficulty.HARD:
                found_hard_block = True
                break
        assert found_hard_block == False, "The normal race way should not have hard block"





