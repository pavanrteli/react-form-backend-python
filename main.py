from flask import request, jsonify
from config import app, db
from models import User

@app.route('/userapi', methods=['POST'])
def create_user():
    name_text = request.json.get('name')
    address_text = request.json.get('address') 
    phoneNo_text = request.json.get('phoneNo') 
    email_text = request.json.get('email')
    password_text= request.json.get('password')

    print("Received data:", name_text, address_text, phoneNo_text, email_text, password_text)
    
    # if not first_name or not last_name or not email:
    #     return jsonify({"error": "Missing required fields"}), 400
    try:
        # create contact and flush to obtain an id
        new_user = User(name_text=name_text, address_text=address_text, phoneNo_text=phoneNo_text, email_text=email_text, password_text=password_text)
        db.session.add(new_user)
        # db.session.flush()  # assigns new_contact.id without committing
        # attach address if provided (set contact_id explicitly to match DB schema)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print("error", str(e))
        return jsonify({"message": str(e)}), 400
    return jsonify({"message":"User created!"}), 201

@app.route('/getcontact/<int:user_id>', methods=['GET'])
def get_user(user_id):
    print("bbbb",user_id)
    user = User.query.get(user_id)
    print(user)
    if user:
        return jsonify(user.json()), 200
    else:
        return jsonify({'error': 'User not found'}), 404

@app.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    json_contacts = list(map(lambda x: x.json(), users))
    return jsonify({"users": json_contacts}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)