from game_display import GameDisplay
from game import Game


def main_loop(gd: GameDisplay) -> None:
    """Initializes the game and runs it according to the rules"""
    game = Game()
    gd.show_score(game.get_score())
    for cell_to_draw in game.cells_to_draw():
        x, y, color = cell_to_draw
        gd.draw_cell(x, y, color)
    gd.end_round()
    flag = True
    while flag:
        key_clicked = gd.get_key_clicked()
        game.move_snake(key_clicked)
        if not game.bump_into():
            flag = False
        game.manage_bomb()
        if game.check_bom_damge() is False:
            flag = False
        game.add_bom()
        if not game.add_apples():
            flag = False
        gd.show_score(game.get_score())
        for cell_to_draw in game.cells_to_draw():
            x, y, color = cell_to_draw
            gd.draw_cell(x, y, color)
        gd.end_round()
