from flask import Flask, request, jsonify
from flask_cors import CORS
import hashlib

app = Flask(__name__)
CORS(app)

# ---------------- CAESAR ----------------
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# ---------------- RAIL FENCE ----------------
def rail_fence_encrypt(text, key):
    rail = [['\n' for _ in range(len(text))] for _ in range(key)]
    dir_down = False
    row, col = 0, 0

    for char in text:
        if row == 0 or row == key - 1:
            dir_down = not dir_down
        rail[row][col] = char
        col += 1
        row += 1 if dir_down else -1

    result = ""
    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result += rail[i][j]
    return result

def rail_fence_decrypt(cipher, key):
    rail = [['\n' for _ in range(len(cipher))] for _ in range(key)]
    dir_down = None
    row, col = 0, 0

    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        rail[row][col] = '*'
        col += 1
        row += 1 if dir_down else -1

    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if rail[i][j] == '*' and index < len(cipher):
                rail[i][j] = cipher[index]
                index += 1

    result = ""
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        result += rail[row][col]
        col += 1
        row += 1 if dir_down else -1

    return result

# ---------------- SHA-512 ----------------
def sha_hash(text):
    return hashlib.sha512(text.encode()).hexdigest()

# ---------------- ROUTES ----------------
@app.route('/caesar', methods=['POST'])
def caesar():
    data = request.json
    text = data['text']
    shift = int(data['shift'])
    mode = data['mode']

    if mode == 'encrypt':
        return jsonify({"result": caesar_encrypt(text, shift)})
    else:
        return jsonify({"result": caesar_decrypt(text, shift)})

@app.route('/railfence', methods=['POST'])
def railfence():
    data = request.json
    text = data['text']
    key = int(data['key'])
    mode = data['mode']

    if mode == 'encrypt':
        return jsonify({"result": rail_fence_encrypt(text, key)})
    else:
        return jsonify({"result": rail_fence_decrypt(text, key)})

@app.route('/sha', methods=['POST'])
def sha():
    data = request.json
    text = data['text']
    return jsonify({"result": sha_hash(text)})

if __name__ == '__main__':
    app.run(debug=True)