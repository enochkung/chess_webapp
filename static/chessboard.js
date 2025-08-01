document.addEventListener('DOMContentLoaded', function() {
    const boardElement = document.getElementById('board');
    const boardSize = 400;
    const squareSize = boardSize / 8;
    let currentPosition = {};
    let checkCount = {};
    const colours = [
    "#3B0000",  
    "#580F0F",  
    "#800000",  
    "#990000",  
    "#B22222",  
    "#CD5C5C",  
    "#FA8072",  
    "#F08080",  
    "#BC8F8F",  
    "#708090",  
    "#F0FFF0",  
    "#F5FFFA",  
    "#90EE90",  
    "#66CDAA",  
    "#3CB371",  
    "#2E8B57",  
    "#228B22",  
    "#006400",  
    "#004B49"   
]
;

    // Initialize the board
    function initBoard() {
        boardElement.innerHTML = '';
        boardElement.style.width = boardSize + 'px';
        boardElement.style.height = boardSize + 'px';
        boardElement.style.display = 'grid';
        boardElement.style.gridTemplateColumns = 'repeat(8, 1fr)';
        boardElement.style.border = '2px solid #333';

        // Create squares
        for (let row = 0; row < 8; row++) {
            for (let col = 0; col < 8; col++) {
                const square = document.createElement('div');
                square.className = 'square';
                square.dataset.pos = String.fromCharCode(97 + col) + (8 - row);
                square.style.width = squareSize + 'px';
                square.style.height = squareSize + 'px';
                square.white_checks = 0;
                square.black_checks = 0;
                square.style.backgroundColor = (row + col) % 2 === 0 ? '#f0d9b5' : '#b58863';
                square.style.display = 'flex';
                square.style.justifyContent = 'center';
                square.style.alignItems = 'center';
                square.style.fontSize = squareSize * 0.8 + 'px';
                boardElement.appendChild(square);
            }
        }

        // Set up starting position
        currentPosition = {
            'a1': 'R', 'b1': 'N', 'c1': 'B', 'd1': 'Q', 'e1': 'K', 'f1': 'B', 'g1': 'N', 'h1': 'R',
            'a2': 'P', 'b2': 'P', 'c2': 'P', 'd2': 'P', 'e2': 'P', 'f2': 'P', 'g2': 'P', 'h2': 'P',
            'a7': 'p', 'b7': 'p', 'c7': 'p', 'd7': 'p', 'e7': 'p', 'f7': 'p', 'g7': 'p', 'h7': 'p',
            'a8': 'r', 'b8': 'n', 'c8': 'b', 'd8': 'q', 'e8': 'k', 'f8': 'b', 'g8': 'n', 'h8': 'r'
        };
        checkCount = {};

        updateBoard();
    }

    // Update board display based on current position
    function updateBoard() {
        document.querySelectorAll('.square').forEach(square => {
            const pos = square.dataset.pos;
            square.textContent = getPieceSymbol(currentPosition[pos] || '');
            if (currentPosition[pos]) {
                square.dataset.piece = currentPosition[pos];
            } else {
                delete square.dataset.piece;
            };
            if (checkCount[pos]) {
                square.white_checks = checkCount[pos][0];
                square.black_checks = checkCount[pos][1];
                if (square.white_checks - square.black_checks <= -10) {
                    square.style.backgroundColor = colours[0]
                }
                else if (square.white_checks - square.black_checks >= 10) {
                    square.style.backgroundColor = colours[20]
                }
                else if (square.white_checks - square.black_checks != 0){
                square.style.backgroundColor = colours[square.white_checks - square.black_checks + 10]}
                };
        });
    }

    // Convert piece notation to symbol
    function getPieceSymbol(piece) {
        const symbols = {
            'K': '♔', 'Q': '♕', 'R': '♖', 'B': '♗', 'N': '♘', 'P': '♙',
            'k': '♚', 'q': '♛', 'r': '♜', 'b': '♝', 'n': '♞', 'p': '♟'
        };
        return symbols[piece] || '';
    }

    // Make a move on the board
    function makeMove(move, i) {
        // Handle simple pawn moves (like e4)
        if (/^[a-h][1-8]$/.test(move)) {
            const file = move[0];
            const target = move;

            // Find the pawn that can move to this square
            for (let rank = 2; rank <= 7; rank++) {
                const source = file + rank;
                if ((
                (currentPosition[source] === 'P' && i%2 == 0) ||
                (currentPosition[source] === 'p' && i%2 == 1)
                ) && rank < 8) {
                    // Simple check - doesn't handle all chess rules
                    currentPosition[target] = currentPosition[source];
                    delete currentPosition[source];
                    updateBoard();
                    return true;
                }
            }
        }
        else if (/^[a-h]x[a-h][1-8]$/.test(move)) {
            const file = move[0];
            const target = move.slice(-2);

            // Find the pawn that can move to this square
            for (let rank = 2; rank <= 7; rank++) {
                const source = file + rank;
                if ((currentPosition[source] === 'P' && i%2 == 0) || (currentPosition[source] === 'p' && i%2 == 1)){
                currentPosition[target] = currentPosition[source];
                delete currentPosition[source];
                updateBoard();
                return true;
            }
        }}
        else if (/^[KQkq]x?[a-h][1-8]$/.test(move)) {
            const piece = move[0];
            let target;
            if (move.includes("x")) {
                target = move.slice(2);
            } else {
                target = move.slice(1);
            };

            for (const [pos, p] of Object.entries(currentPosition)) {
                if (p === piece) {
                currentPosition[target] = piece;
                delete currentPosition[pos];
                updateBoard();
                return true;
                }
                }
        }
        // Handle piece moves (like Nf3)
        else if (/^[RBNrbn][a-h]x?[a-h][1-8]$/.test(move)) {
            const piece = move[0];
            const target = move.slice(-2);
            const specific = move[1];
            const take = move[2];

            // Find the piece that can move to target (simplified)
            for (const [pos, p] of Object.entries(currentPosition)) {
                if (p === piece && pos.includes(specific)) {
                    console.log(p.includes(piece))
                    currentPosition[target] = piece;
                    delete currentPosition[pos];
                    updateBoard();
                    return true;
                }
            }
        }

        return false;
    }

    // Initialize the board
    initBoard();

    // Game controls
    document.getElementById('load-btn').addEventListener('click', async () => {
        const pgn = document.getElementById('pgn-input').value;
        const moves = pgn.replaceAll('\n', ' ').split(' ')
//        pgn.split(/\d+\./).filter(m => m.trim()).map(m => m.trim().split(' ')[0]);
        // Reset board
        initBoard();

        // Make each move
        var i = 0;
        moves.forEach(move => {
            if (move) {
                makeMove(move, i);
                i++;
            }
        });

//        post to python to analyze
    try {
        // Send data to Python
        const response = await fetch('/process', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ data: currentPosition })
        });

        // Get Python's response
        const result = await response.json();
        checkCount = result.result
        console.log(checkCount)

    } catch (error) {
        console.log('/process bug')
    };

    updateBoard();

        document.getElementById('move-info').textContent = `Executed ${moves.length} moves`;
    });

    document.getElementById('reset-btn').addEventListener('click', initBoard);
});