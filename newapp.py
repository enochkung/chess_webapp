from flask import Flask, render_template, request, jsonify
import re

from board_analysis import space_checks
import pandas as pd

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/parse_pgn', methods=['POST'])
def parse_pgn():
    pgn = request.form.get('pgn', '')

    # Simple PGN parser
    clean_pgn = re.sub(r'\{.*?\}', '', pgn)  # Remove comments
    clean_pgn = re.sub(r'\[.*?\]', '', clean_pgn)  # Remove metadata

    moves = []
    move_regex = re.compile(r'(\d+\.\s+)?([KQRBN]?[a-h]?[1-8]?x?[a-h][1-8](=[QRBN])?[+#]?|O-O-O|O-O)')
    for match in move_regex.finditer(clean_pgn):
        move = match.group(2)
        if move:
            moves.append(move)

    return jsonify({"moves": moves})

@app.route('/process', methods=['POST'])
def process():
    current_pos = request.json['data']
    checks = space_checks(current_pos)
    return jsonify({'result': checks}), 200


if __name__ == '__main__':
    app.run(debug=True)