from typing import Dict, Tuple

import numpy as np

ranks = list(range(1, 9))
files = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
checks = {
    'white': {
        'P': [np.array([1, -1]), np.array([-1, -1])],
        'N': [np.array([i * 2, j * 1]) for i in [-1, 1] for j in [-1, 1]] +
             [np.array([i * 1, j * 2]) for i in [-1, 1] for j in [-1, 1]],
        'B': [np.array([i * 1, j * 1]) for i in [-1, 1] for j in [-1, 1]],
        'R': [np.array([i, 0]) for i in [-1, 1]] + [np.array([0, i]) for i in [-1, 1]],
        'Q': [np.array([i * 1, j * 1]) for i in [-1, 1] for j in [-1, 1]] + [i * np.array([1, 0]) for i in [-1, 1]] + [i * np.array([0, 1]) for i in [-1, 1]],
        'K': [np.array([i * 1, j * 1]) for i in [-1, 1] for j in [-1, 1]] + [i * np.array([1, 0]) for i in [-1, 1]] + [i * np.array([0, 1]) for i in [-1, 1]]
    },
    'black': {
        'p': [np.array([1, 1]), np.array([-1, 1])],
        'n': [np.array([i * 2, j * 1]) for i in [-1, 1] for j in [-1, 1]] +
             [np.array([i * 1, j * 2]) for i in [-1, 1] for j in [-1, 1]],
        'b': [np.array([i * 1, j * 1]) for i in [-1, 1] for j in [-1, 1]],
        'r': [np.array([i, 0]) for i in [-1, 1]] + [np.array([0, i]) for i in [-1, 1]],
        'q': [np.array([i * 1, j * 1]) for i in [-1, 1] for j in [-1, 1]] + [i * np.array([1, 0]) for i in [-1, 1]] + [i * np.array([0, 1]) for i in [-1, 1]],
        'k': [np.array([i * 1, j * 1]) for i in [-1, 1] for j in [-1, 1]] + [i * np.array([1, 0]) for i in [-1, 1]] + [i * np.array([0, 1]) for i in [-1, 1]]
    }
}

scores = [1, 3, 3, 5, 9, 1]


def pos_text_to_tuple(pos: str) -> Tuple[int, int]:
    """
    'a1' goes to (0, 0)
    :param pos:
    :return:
    """
    return [(file_index, rank_index) for file_index, file in enumerate(files)
            for rank_index, rank in enumerate(ranks) if file in pos and str(rank) in pos][0]


def pos_tuple_to_text(pos: Tuple[int, int]) -> str:
    if any(x < 0 for x in pos):
        return ''
    try:
        return files[pos[0]] + str(ranks[pos[1]])
    except IndexError:
        return ''


def space_checks(current_pos: Dict[str, str]) -> Dict[str, Tuple[int, int]]:
    """
    For each position, return a tuple of 2 numbers: number of protections from white and number of protections from black
    :param current_pos:
    :return:
    """
    checks_by_pos = dict()
    for file_index, file in enumerate(files):
        for rank_index, rank in enumerate(ranks):
            pos_array = np.array([file_index, rank_index])
            pos_text = pos_tuple_to_text((file_index, rank_index))
            checks_by_pos.setdefault(pos_text, [0, 0])

            """Check pawns"""
            # Check white pawns
            checks_by_pos[pos_text][0] += scores[0] * len(
                [check for check in checks['white']['P']
                 if all(0 <= x < 8 for x in (pos_array + check))
                 and 'P' in current_pos.get(pos_tuple_to_text(tuple(pos_array + check)), '')])
            # Check black pawns
            checks_by_pos[pos_text][1] += scores[0] * len(
                [check for check in checks['black']['p']
                 if all(0 <= x < 8 for x in (pos_array + check))
                 and 'p' in current_pos.get(pos_tuple_to_text(tuple(pos_array + check)), '')])

            """Check knights"""
            # Check white knights
            checks_by_pos[pos_text][0] += scores[1] * len(
                [check for check in checks['white']['N']
                 if all(0 <= x < 8 for x in (pos_array + check))
                 and 'N' in current_pos.get(pos_tuple_to_text(tuple(pos_array + check)), '')]
            )
            # Check black knights
            checks_by_pos[pos_text][1] += scores[1] * len(
                [check for check in checks['black']['n']
                 if all(0 <= x < 8 for x in (pos_array + check))
                 and 'n' in current_pos.get(pos_tuple_to_text(tuple(pos_array + check)), '')]
            )

            """Check bishops"""
            # Check white bishops
            for direction in checks['white']['B']:
                hit = False
                for i in range(1, 8):
                    pos = current_pos.get(pos_tuple_to_text(tuple(pos_array + direction * i)))
                    if pos is not None and not hit:
                        if 'B' in pos:
                            checks_by_pos[pos_text][0] += scores[2]
                        hit = True

            # Check black bishops
            for direction in checks['black']['b']:
                hit = False
                for i in range(1, 8):
                    pos = current_pos.get(pos_tuple_to_text(tuple(pos_array + direction * i)))
                    if pos is not None and not hit:
                        if 'b' in pos:
                            checks_by_pos[pos_text][1] += scores[2]
                        hit = True

            """Check rooks"""
            # Check white rooks
            for direction in checks['white']['R']:
                hit = False
                for i in range(1, 8):
                    pos = current_pos.get(pos_tuple_to_text(tuple(pos_array + direction * i)))
                    if pos is not None and not hit:
                        if 'R' in pos:
                            checks_by_pos[pos_text][0] += scores[3]
                        hit = True

            # Check black rooks
            for direction in checks['black']['r']:
                hit = False
                for i in range(1, 8):
                    pos = current_pos.get(pos_tuple_to_text(tuple(pos_array + direction * i)))
                    if pos is not None and not hit:
                        if 'r' in pos:
                            checks_by_pos[pos_text][1] += scores[3]
                        hit = True

            """Check queen"""
            # Check white queen
            for direction in checks['white']['Q']:
                hit = False
                for i in range(1, 8):
                    pos = current_pos.get(pos_tuple_to_text(tuple(pos_array + direction * i)))
                    if pos is not None and not hit:
                        if 'Q' in pos:
                            checks_by_pos[pos_text][0] += scores[4]
                        hit = True

            # Check black queen
            for direction in checks['black']['q']:
                hit = False
                for i in range(1, 8):
                    pos = current_pos.get(pos_tuple_to_text(tuple(pos_array + direction * i)))
                    if pos is not None and not hit:
                        if 'q' in pos:
                            checks_by_pos[pos_text][1] += scores[4]
                        hit = True

            """Check king"""
            # Check white king
            for direction in checks['white']['K']:
                hit = False
                for i in range(1, 2):
                    pos = current_pos.get(pos_tuple_to_text(tuple(pos_array + direction * i)))
                    if pos is not None and not hit:
                        if 'K' in pos:
                            checks_by_pos[pos_text][0] += scores[5]
                        hit = True

            # Check black king
            for direction in checks['black']['k']:
                hit = False
                for i in range(1, 2):
                    pos = current_pos.get(pos_tuple_to_text(tuple(pos_array + direction * i)))
                    if pos is not None and not hit:
                        if 'k' in pos:
                            checks_by_pos[pos_text][1] += scores[5]
                        hit = True

    return checks_by_pos
