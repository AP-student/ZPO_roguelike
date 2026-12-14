from board_folder.board_classes import Board

#LLM: Claude; test_board_builds()

def test_board_builds():
    b = Board()
    assert len(b.biomes()) == 4