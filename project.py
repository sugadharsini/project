from flask import Flask, render_template, flash, request, session,send_file
from flask import render_template, redirect, url_for, request,jsonify
#from wtforms import Form, TextField, TextAreaField, validators, StringField, SubmitField
from werkzeug.utils import secure_filename
import datetime
import mysql.connector
from flask_mail import Mail, Message
import sys

app = Flask(__name__)
app.config['DEBUG']
app.config['SECRET_KEY'] = '7d441f27d441f27567d441f2b6176a'

# ============================
# EMAIL CONFIGURATION
# ============================
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'testsam360@gmail.com'  # Change this to your email
app.config['MAIL_PASSWORD'] = 'rddwmbynfcbgpywf'      # Change this to your app password
app.config['MAIL_DEFAULT_SENDER'] = 'testsam360@gmail.com'  # Change this to your email

mail = Mail(app)

# ============================
# EMAIL UTILITY FUNCTIONS
# ============================

def send_match_notification_email(match_name, stadium_name, date, seat_type, price):
    """Send notification to all users about new match"""
    try:
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cur = conn.cursor()
        cur.execute("SELECT email FROM regtb")
        users = cur.fetchall()
        conn.close()
        
        if not users:
            return False
        
        for (user_email,) in users:
            try:
                subject = f"🎫 New Match Alert: {match_name} at {stadium_name}"
                
                body = f"""
                <html>
                    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                        <h2 style="color: #2c3e50;">🎫 New Match Available!</h2>
                        <p>Dear User,</p>
                        <p>A new exciting match has been added to our platform:</p>
                        
                        <div style="background-color: #ecf0f1; padding: 15px; border-radius: 5px; margin: 20px 0;">
                            <p><strong>Match Name:</strong> {match_name}</p>
                            <p><strong>Stadium:</strong> {stadium_name}</p>
                            <p><strong>Date:</strong> {date}</p>
                            <p><strong>Seat Type:</strong> {seat_type}</p>
                            <p><strong>Price:</strong> ₹{price}</p>
                        </div>
                        
                        <p>Don't miss out! Book your tickets now at <a href="http://localhost:5000">Stadium Ticket Booking System</a></p>
                        
                        <p>Best regards,<br><strong>Stadium Ticket Booking Team</strong></p>
                    </body>
                </html>
                """
                
                msg = Message(
                    subject=subject,
                    recipients=[user_email],
                    html=body
                )
                mail.send(msg)
                print(f"✅ Notification sent to {user_email}")
            except Exception as e:
                print(f"❌ Failed to send email to {user_email}: {e}")
        
        return True
    except Exception as e:
        print(f"❌ Error sending notifications: {e}")
        return False


def send_booking_confirmation_email(user_email, user_name, stadium_name, seat_type, price, seats, date, amount, phone, address):
    """Send booking confirmation email to user"""
    try:
        subject = f"🎫 Booking Confirmation - {stadium_name}"
        
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <h2 style="color: #2c3e50;">✅ Booking Confirmed!</h2>
                <p>Dear <strong>{user_name}</strong>,</p>
                <p>Thank you for booking with us! Here are your booking details:</p>
                
                <div style="background-color: #ecf0f1; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="color: #2c3e50;">Booking Details</h3>
                    <p><strong>Stadium:</strong> {stadium_name}</p>
                    <p><strong>Seat Type:</strong> {seat_type}</p>
                    <p><strong>Number of Seats:</strong> {seats}</p>
                    <p><strong>Price per Seat:</strong> ₹{price}</p>
                    <p><strong>Total Amount:</strong> <span style="color: #e74c3c; font-size: 18px;"><strong>₹{amount}</strong></span></p>
                    <p><strong>Match Date:</strong> {date}</p>
                </div>
                
                <div style="background-color: #e8f8f5; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="color: #2c3e50;">Your Details</h3>
                    <p><strong>Name:</strong> {user_name}</p>
                    <p><strong>Phone:</strong> {phone}</p>
                    <p><strong>Address:</strong> {address}</p>
                </div>
                
                <p style="background-color: #fff3cd; padding: 10px; border-left: 4px solid #ff9800; margin: 20px 0;">
                    <strong>📌 Important:</strong> Please arrive at least 30 minutes before the match starts. Bring a valid ID for verification.
                </p>
                
                <p>For any questions or cancellations, please visit your bookings page.</p>
                
                <p>Thank you for choosing us!<br><strong>Stadium Ticket Booking Team</strong></p>
            </body>
        </html>
        """
        
        msg = Message(
            subject=subject,
            recipients=[user_email],
            html=body
        )
        mail.send(msg)
        print(f"✅ Booking confirmation email sent to {user_email}")
        return True
    except Exception as e:
        print(f"❌ Error sending booking confirmation email: {e}")
        return False


def send_parking_booking_email(user_email, user_name, stadium_name, parking_type, price, slots, date, amount, phone, address):
    """Send parking booking confirmation email to user"""
    try:
        subject = f"🅿️ Parking Booking Confirmation - {stadium_name}"
        
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <h2 style="color: #2c3e50;">✅ Parking Booking Confirmed!</h2>
                <p>Dear <strong>{user_name}</strong>,</p>
                <p>Your parking slot has been successfully booked! Here are your booking details:</p>
                
                <div style="background-color: #ecf0f1; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="color: #2c3e50;">Parking Details</h3>
                    <p><strong>Stadium:</strong> {stadium_name}</p>
                    <p><strong>Parking Type:</strong> {parking_type}</p>
                    <p><strong>Number of Slots:</strong> {slots}</p>
                    <p><strong>Price per Slot:</strong> ₹{price}</p>
                    <p><strong>Total Amount:</strong> <span style="color: #e74c3c; font-size: 18px;"><strong>₹{amount}</strong></span></p>
                    <p><strong>Match Date:</strong> {date}</p>
                </div>
                
                <div style="background-color: #e8f8f5; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="color: #2c3e50;">Your Details</h3>
                    <p><strong>Name:</strong> {user_name}</p>
                    <p><strong>Phone:</strong> {phone}</p>
                    <p><strong>Address:</strong> {address}</p>
                </div>
                
                <p style="background-color: #fff3cd; padding: 10px; border-left: 4px solid #ff9800; margin: 20px 0;">
                    <strong>📌 Note:</strong> Parking slot is reserved until match end. Please collect parking receipt for verification.
                </p>
                
                <p>Thank you for choosing our parking facility!<br><strong>Stadium Ticket Booking Team</strong></p>
            </body>
        </html>
        """
        
        msg = Message(
            subject=subject,
            recipients=[user_email],
            html=body
        )
        mail.send(msg)
        print(f"✅ Parking booking confirmation email sent to {user_email}")
        return True
    except Exception as e:
        print(f"❌ Error sending parking booking confirmation email: {e}")
        return False


def send_food_booking_email(user_email, user_name, stadium_name, food_name, price, qty, date, amount, phone, address):
    """Send food booking confirmation email to user"""
    try:
        subject = f"🍽️ Food Order Confirmation - {stadium_name}"
        
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <h2 style="color: #2c3e50;">✅ Food Order Confirmed!</h2>
                <p>Dear <strong>{user_name}</strong>,</p>
                <p>Thank you for ordering food with us! Here are your order details:</p>
                
                <div style="background-color: #ecf0f1; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="color: #2c3e50;">Order Details</h3>
                    <p><strong>Stadium:</strong> {stadium_name}</p>
                    <p><strong>Food Item:</strong> {food_name}</p>
                    <p><strong>Quantity:</strong> {qty}</p>
                    <p><strong>Price per Item:</strong> ₹{price}</p>
                    <p><strong>Total Amount:</strong> <span style="color: #e74c3c; font-size: 18px;"><strong>₹{amount}</strong></span></p>
                    <p><strong>Match Date:</strong> {date}</p>
                </div>
                
                <div style="background-color: #e8f8f5; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="color: #2c3e50;">Your Details</h3>
                    <p><strong>Name:</strong> {user_name}</p>
                    <p><strong>Phone:</strong> {phone}</p>
                    <p><strong>Address:</strong> {address}</p>
                </div>
                
                <p style="background-color: #fff3cd; padding: 10px; border-left: 4px solid #ff9800; margin: 20px 0;">
                    <strong>📌 Note:</strong> You can collect your order at the food counter on the match day.
                </p>
                
                <p>Enjoy your meal!<br><strong>Stadium Ticket Booking Team</strong></p>
            </body>
        </html>
        """
        
        msg = Message(
            subject=subject,
            recipients=[user_email],
            html=body
        )
        mail.send(msg)
        print(f"✅ Food order confirmation email sent to {user_email}")
        return True
    except Exception as e:
        print(f"❌ Error sending food order confirmation email: {e}")
        return False


@app.route("/")
def homepage():
    return render_template('index.html')

# Chatbot routes
@app.route("/chatbot")
def chatbot():
    return render_template('chatbot.html')

@app.route("/chat", methods=['POST'])
def chat():
    user_message = request.json.get('message', '').lower()
    response = get_chatbot_response(user_message)
    return jsonify({'response': response})

def get_chatbot_response(message):
    """Rule-based chatbot logic"""
    import re
    
    # Greeting patterns
    if re.search(r'\b(hi|hello|hey|good morning|good evening)\b', message):
        return "Hello! Welcome to Stadium Ticket Booking System. How can I help you today?\n\nYou can ask me about:\n• Available stadiums\n• Booking seats\n• Parking information\n• Food options\n• Your bookings"
    
    # Help patterns
    if re.search(r'\b(help|what can you do|options)\b', message):
        return "I can help you with:\n1. View available stadiums\n2. Search for seats\n3. Book tickets\n4. Check parking availability\n5. Browse food options\n6. View your bookings\n\nJust ask me what you'd like to do!"
    
    # Stadium information
    if re.search(r'\b(stadium|stadiums|venues?)\b', message):
        return get_stadium_info()
    
    # Seat availability
    if re.search(r'\b(seat|seats|available|book|ticket)\b', message):
        return get_seat_info()
    
    # Parking information
    if re.search(r'\b(park|parking)\b', message):
        return get_parking_info()
    
    # Food information
    if re.search(r'\b(food|snack|drink|eat)\b', message):
        return get_food_info()
    
    # View bookings
    if re.search(r'\b(my booking|bookings|reservation)\b', message):
        if 'uname' in session:
            return get_user_bookings()
        else:
            return "Please login first to view your bookings."
    
    # Price inquiry
    if re.search(r'\b(price|cost|how much)\b', message):
        return "Prices vary by stadium and seat type. Would you like to know about:\n• Seat prices\n• Parking prices\n• Food prices"
    
    # Default response
    return "I'm not sure I understand. Could you please rephrase?\n\nYou can ask me about:\n• Stadiums\n• Seats\n• Parking\n• Food\n• Your bookings"

def get_stadium_info():
    """Get list of available stadiums"""
    try:
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cur = conn.cursor()
        cur.execute("SELECT name, address FROM stadium")
        stadiums = cur.fetchall()
        conn.close()
        
        if stadiums:
            response = "Here are our available stadiums:\n\n"
            for idx, (name, address) in enumerate(stadiums, 1):
                response += f"{idx}. {name}\n   Location: {address}\n\n"
            response += "Would you like to see available seats at any stadium?"
            return response
        else:
            return "Currently, no stadiums are registered. Please check back later."
    except Exception as e:
        return "Sorry, I'm having trouble accessing stadium information right now."

def get_seat_info():
    """Get available seats information"""
    try:
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cur = conn.cursor()
        cur.execute("SELECT mname, date, sname, stype, seat, price FROM addseat")
        seats = cur.fetchall()
        conn.close()
        
        if seats:
            response = "Here are available seats:\n\n"
            for match, date, stadium, seat_type, available, price in seats:
                response += f"🏟️ {match}\n"
                response += f"   📍 {stadium}\n"
                response += f"   📅 Date: {date}\n"
                response += f"   💺 Type: {seat_type}\n"
                response += f"   🎫 Available: {available} seats\n"
                response += f"   💰 Price: ₹{price}\n\n"
            response += "To book, please visit our booking page!"
            return response
        else:
            return "Currently, no seats are available. Please check back later."
    except Exception as e:
        return "Sorry, I'm having trouble accessing seat information right now."

def get_parking_info():
    """Get parking information"""
    try:
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cur = conn.cursor()
        cur.execute("SELECT sname, name, slot, price FROM parking")
        parking = cur.fetchall()
        conn.close()
        
        if parking:
            response = "Here's our parking information:\n\n"
            for stadium, park_type, slots, price in parking:
                response += f"🅿️ {stadium}\n"
                response += f"   Type: {park_type}\n"
                response += f"   Available Slots: {slots}\n"
                response += f"   Price: ₹{price}\n\n"
            response += "Would you like to book a parking slot?"
            return response
        else:
            return "Currently, no parking information is available."
    except Exception as e:
        return "Sorry, I'm having trouble accessing parking information right now."

def get_food_info():
    """Get food information"""
    try:
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cur = conn.cursor()
        cur.execute("SELECT name1, name, price FROM food")
        foods = cur.fetchall()
        conn.close()
        
        if foods:
            response = "Here are our food options:\n\n"
            for food_type, name, price in foods:
                response += f"🍽️ {name}\n"
                response += f"   Category: {food_type}\n"
                response += f"   Price: ₹{price}\n\n"
            response += "You can order food along with your ticket booking!"
            return response
        else:
            return "Currently, no food options are available."
    except Exception as e:
        return "Sorry, I'm having trouble accessing food information right now."

def get_user_bookings():
    """Get user's booking history"""
    try:
        uname = session.get('uname')
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cur = conn.cursor()
        cur.execute("SELECT sname, stype, seat, amount, date FROM booking WHERE uname=%s", (uname,))
        bookings = cur.fetchall()
        conn.close()
        
        if bookings:
            response = "Your bookings:\n\n"
            for stadium, seat_type, seats, amount, date in bookings:
                response += f"🎫 {stadium}\n"
                response += f"   Type: {seat_type}\n"
                response += f"   Seats: {seats}\n"
                response += f"   Amount: ₹{amount}\n"
                response += f"   Date: {date}\n\n"
            return response
        else:
            return "You don't have any bookings yet. Would you like to book tickets now?"
    except Exception as e:
        return "Sorry, I'm having trouble accessing your bookings right now."

@app.route("/admin")
def admin():
    return render_template('admin.html')
@app.route("/adminhome")
def adminhome():

    return render_template('adminhome.html')
@app.route("/Stadium")
def Stadium():
    return render_template('Stadium.html')
@app.route("/newstadium")
def newstadium():
    return render_template('newstadium.html')
@app.route("/user")
def user():
    return render_template('user.html')
@app.route("/viewuser")
def viewuser():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()

    return render_template('viewuser.html',data=data)

@app.route("/viewstadium")
def viewstadium():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM stadium ")
    data = cur.fetchall()
    return render_template('viewstadium.html',data=data)

@app.route("/viewstadium2")
def viewstadium2():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM stadium ")
    data = cur.fetchall()
    return render_template('viewstadium2.html',data=data)

@app.route("/viewsta")
def viewsta():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM addseat ")
    data = cur.fetchall()
    return render_template('viewstadium1.html',data=data)
@app.route("/viewbooking")
def viewbooking():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM booking ")
    data = cur.fetchall()
    return render_template('viewbooking.html',data=data)

@app.route("/userreg")
def userreg():
    return render_template('register.html')

@app.route("/viewpark")
def viewpark():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM parking ")
    data = cur.fetchall()

    return render_template('viewpark.html',data=data)
@app.route("/viewfood")
def viewfood():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM food ")
    data = cur.fetchall()

    return render_template('viewfood.html',data=data)

@app.route("/NewUser")
def NewUser():
    return render_template('NewUser.html')
@app.route("/shome")
def shome():
    return render_template('stadiumhome.html')
@app.route("/adddetails")
def adddetails():
    return render_template('adddetails.html')
@app.route("/parking")
def parking():
    return render_template('parking.html')
@app.route("/userhome")
def userhome():
    uname=session['uname']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where uname='" + uname + "'")
    data = cur.fetchall()
    return render_template('userhome.html',data=data)
@app.route("/food")
def food():
    return render_template('food.html')
@app.route("/viewstadium1")
def viewstadium1():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM addseat ")
    data = cur.fetchall()
    return render_template('viewstadium1.html', data=data)
    #return render_template('viewstadium1.html')
@app.route("/AdminHome")
def AdminHome():

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()
    return render_template('AdminHome.html', data=data)

@app.route("/UserHome")
def UserHome():
    uname=session['uname']

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where UserName='"+uname+"' ")
    data = cur.fetchall()
    return render_template('UserHome.html', data=data)




@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    error = None
    if request.method == 'POST':
       if request.form['uname'] == 'admin' and request.form['password'] == 'admin':

           conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
           # cursor = conn.cursor()
           cur = conn.cursor()
           cur.execute("SELECT * FROM regtb ")
           data = cur.fetchall()
           return render_template('AdminHome.html', data=data)

       else:

           alert = 'Username or Password is wrong'
           return render_template('goback.html', data=alert)

@app.route("/userregister", methods=['GET', 'POST'])
def userregister():
    if request.method == 'POST':

        name1 = request.form['name']
        gender1 = request.form['gender']
        Age = request.form['age']
        email = request.form['email']
        pnumber = request.form['phone']
        loc = request.form['loc']
        address = request.form['address']

        uname = request.form['uname']
        password = request.form['psw']


        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO regtb VALUES ('','" + name1 + "','" + gender1 + "','" + Age + "','" + email + "','" + pnumber + "','"+loc+"','" + address + "','" + uname + "','" + password + "')")
        conn.commit()
        conn.close()
        # return 'file register successfully'


    return render_template('user.html')

@app.route("/userlogin", methods=['GET', 'POST'])
def userlogin():
    error = None
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['uname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where uname='" + username + "' and password='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            alert = 'Username or Password is wrong'
            return render_template('goback.html', data=alert)
        else:

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
            # cursor = conn.cursor()
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb where uname='" + username + "' and Password='" + password + "'")
            data = cur.fetchall()

            return render_template('UserHome.html', data=data )

@app.route("/stadiumreg", methods=['GET', 'POST'])
def stadiumreg():
    if request.method == 'POST':

        name1 = request.form['name']

        email = request.form['email']
        pnumber = request.form['pnumber']
        address = request.form['address']

        uname = request.form['uname']
        password = request.form['password']


        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO stadium VALUES ('','" + name1 + "','" + email + "','" + pnumber + "','" + address + "','" + uname + "','" + password + "')")
        conn.commit()
        conn.close()
        # return 'file register successfully'


    return render_template('stadium.html')

@app.route("/stalogin", methods=['GET', 'POST'])
def stalogin():
    error = None
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['uname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute("SELECT * from stadium where uname='" + username + "' and password='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            alert = 'Username or Password is wrong'
            return render_template('goback.html', data=alert)
        else:

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
            # cursor = conn.cursor()
            cur = conn.cursor()
            cur.execute("SELECT * FROM stadium where uname='" + username + "' and password='" + password + "'")
            data = cur.fetchone()
            sid=data[0]
            sname=data[1]
            session['sid']=sid
            session['sname']=sname

            return render_template('stadiumhome.html')
@app.route("/addseat", methods=['GET', 'POST'])
def addseat():
    if request.method == 'POST':

        name1 = request.form['stype']
        mname = request.form['mname']
        date = request.form['date']

        seat = request.form['seat']
        price = request.form['price']
        details = request.form['details']
        sname=session['sname']
        sid=session['sid']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO addseat VALUES ('','"+mname+"','"+date+"','"+sname+"','" + name1 + "','" + seat + "','" + price + "','" + details + "','"+str(sid)+"')")
        conn.commit()
        conn.close()
        
        # Send notification emails to all users about new match
        send_match_notification_email(mname, sname, date, name1, price)
        
        # return 'file register successfully'

    return render_template('adddetails.html')

@app.route("/addpark", methods=['GET', 'POST'])
def addpark():
    if request.method == 'POST':

        name1 = request.form['ptype']

        slot = request.form['slot']
        price = request.form['price']
        details = request.form['details']
        sname=session['sname']
        sid=session['sid']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO parking VALUES ('','"+sname+"','" + name1 + "','" + slot + "','" + price + "','" + details + "','"+str(sid)+"')")
        conn.commit()
        conn.close()
        # return 'file register successfully'

    return render_template('parking.html')

@app.route("/addfood", methods=['GET', 'POST'])
def addfood():
    if request.method == 'POST':
        name1 = request.form['ptype']
        name = request.form['name']
        price = request.form['price']
        details = request.form['details']
        file = request.files['file']
        file.save("static/upload/" + file.filename)
        sname=session['sname']
        sid=session['sid']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO food VALUES ('','"+sname+"','" + name1 + "','" + name + "','" + price + "','" + details + "','"+str(sid)+"','"+file.filename+"')")
        conn.commit()
        conn.close()
        # return 'file register successfully'

    return render_template('food.html')
@app.route("/viewbooking1")
def viewbooking1():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM booking ")
    data = cur.fetchall()
    #return render_template('search.html', data=data)

    return render_template('viewbooking1.html',data=data)

@app.route("/search")
def search():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook' , charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM stadium ")
    data = cur.fetchall()
    return render_template('search.html', data=data)

    #return render_template('search.html')

@app.route("/bview")
def bview():
    id = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM addseat where id='"+id+"' ")
    data = cur.fetchall()
    return render_template('search1.html', data=data)
@app.route("/book")
def book():
    id = request.args.get('id')
    session['sid']=id
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM addseat where id='" + id + "' ")
    data = cur.fetchone()

    return render_template('book.html',data=data)

@app.route("/booking", methods=['GET', 'POST'])
def booking():
    if request.method == 'POST':
        sid=session['sid']
        sname = request.form['sname']
        stype = request.form['stype']
        price = request.form['price']
        date = request.form['date']

        seat = request.form['seats']
        amount=float(price) * float(seat)
        uname=session['uname']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        # cursor = conn.cursor()
        cur = conn.cursor()
        cur.execute("SELECT * FROM regtb where uname='" + uname + "' ")
        data = cur.fetchone()
        uname1=data[1]
        email=data[4]
        phone=data[5]
        address=data[6]

        sid=session['sid']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO booking VALUES ('','"+sid+"','" + sname + "','" + stype + "','" + price + "','" + date + "','"+seat+"','"+str(amount)+"','"+uname1+"','"+phone+"','"+address+"','1')")
        conn.commit()
        conn.close()
        
        # Send booking confirmation email to user
        send_booking_confirmation_email(email, uname1, sname, stype, price, seat, date, amount, phone, address)
        
        # return 'file register successfully'

    return render_template('payment.html',data=amount)
@app.route("/viewdetails")
def viewdetails():
    uname=session['uname']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM booking where uname='"+uname+"' ")
    data = cur.fetchall()
    conn1 = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur1 = conn1.cursor()
    cur1.execute("SELECT * FROM booking1 where uname='" + uname + "' ")
    data1 = cur1.fetchall()
    conn11 = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur11 = conn11.cursor()
    cur11.execute("SELECT * FROM booking2 where uname='" + uname + "' ")
    data11 = cur11.fetchall()

    return render_template('viewdetails.html', data=data,data1=data1,data2=data11)
@app.route("/pay", methods=['GET', 'POST'])
def pay():
    if request.method == 'POST':
        return "Amount Transfer Successfull"
@app.route("/pview")
def pview():
    id = request.args.get('id')
    session['sid']=id
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM parking where id='" + id + "' ")
    data = cur.fetchone()

    return render_template('book1.html',data=data)
@app.route("/booking1", methods=['GET', 'POST'])
def booking1():
    if request.method == 'POST':
        sid=session['sid']
        sname = request.form['sname']
        stype = request.form['stype']
        price = request.form['price']
        date = request.form['date']

        seat = request.form['slot']
        amount=float(price) * float(seat)
        uname=session['uname']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        # cursor = conn.cursor()
        cur = conn.cursor()
        cur.execute("SELECT * FROM regtb where uname='" + uname + "' ")
        data = cur.fetchone()
        uname1=data[1]
        email=data[4]
        phone=data[5]
        address=data[6]

        sid=session['sid']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO booking1 VALUES ('','"+sid+"','" + sname + "','" + stype + "','" + price + "','" + date + "','"+seat+"','"+str(amount)+"','"+uname1+"','"+phone+"','"+address+"','1')")
        conn.commit()
        conn.close()
        
        # Send parking booking confirmation email to user
        send_parking_booking_email(email, uname1, sname, stype, price, seat, date, amount, phone, address)
        
        # return 'file register successfully'

    return render_template('payment.html',data=price)

@app.route("/fview")
def fview():
    id = request.args.get('id')
    session['sid']=id
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
    # cursor = conn.cursor()
    cur = conn.cursor()
    cur.execute("SELECT * FROM food where id='" + id + "' ")
    data = cur.fetchone()

    return render_template('book2.html',data=data)
@app.route("/booking2", methods=['GET', 'POST'])
def booking2():
    if request.method == 'POST':
        sid=session['sid']
        sname = request.form['sname']
        stype = request.form['stype']
        price = request.form['price']
        date = request.form['date']

        qty = request.form['qty']
        amount=float(price) * float(qty)
        uname=session['uname']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        # cursor = conn.cursor()
        cur = conn.cursor()
        cur.execute("SELECT * FROM regtb where uname='" + uname + "' ")
        data = cur.fetchone()
        uname1=data[1]
        email=data[4]
        phone=data[5]
        address=data[6]

        sid=session['sid']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='stadiumbook', charset='utf8')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO booking2 VALUES ('','"+sid+"','" + sname + "','" + stype + "','" + price + "','" + date + "','"+qty+"','"+str(amount)+"','"+uname1+"','"+phone+"','"+address+"','1')")
        conn.commit()
        conn.close()
        
        # Send food order confirmation email to user
        send_food_booking_email(email, uname1, sname, stype, price, qty, date, amount, phone, address)
        
        # return 'file register successfully'

    return render_template('payment.html',data=amount)
if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)