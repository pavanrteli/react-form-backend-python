from config import db

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name_text = db.Column(db.String(100), nullable=False)
    address_text = db.Column(db.String(200), nullable=False)
    phoneNo_text = db.Column(db.String(15), nullable=False)
    email_text= db.Column(db.String(100), unique=True, nullable=False)
    password_text = db.Column(db.String(100), nullable=False)

    def json(self):
            return {
                'id': self.id,
                'name': self.name_text,
                'address': self.address_text,
                'phone_no': self.phoneNo_text,
                'email': self.email_text,
                'password': self.password_text
            }
