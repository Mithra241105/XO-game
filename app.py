from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check_winner', methods=['POST'])
def check_winner():
    data = request.json
    board = data.get('board', [])
    winner = get_winner(board)
    return jsonify({'winner': winner})

def get_winner(board):
    # Rows, columns and diagonals
    lines = []
    for i in range(3):
        lines.append(board[i])  # rows
        lines.append([board[0][i], board[1][i], board[2][i]])  # columns
    lines.append([board[0][0], board[1][1], board[2][2]])  # main diagonal
    lines.append([board[0][2], board[1][1], board[2][0]])  # anti-diagonal

    for line in lines:
        if line[0] and line[0] == line[1] == line[2]:
            return line[0]
    if all(cell for row in board for cell in row):
        return 'Draw'
    return None

if __name__ == '__main__':
    app.run(debug=False)