from flask import Flask

app = Flask(__name__)

all_friends = [
    'Anna',
    'Beatrice',
    'Chloe',
    'Daphne',
    'Emma'
]

# MVT architecture

@app.route('/hello')
def index():
    return "Hello world"

@app.route('/friends')
def friends():
    friend_list_str = ""
    for f in all_friends:
        friend_list_str += f"<li>{f}</li>"
    
    return f"<ol>{friend_list_str}</ol>"

# route variable
@app.route('/friends/<int:id>')
def friend_detail(id: int):
    try:
        friend = all_friends[id - 1]
    except IndexError:
        return f"Friend with id {id} does not exist..."
    return f"<h2>{friend}</h2>"



if __name__ == "__main__":
    app.run(debug=True)