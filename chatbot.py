from flask import Flask, render_template, request, jsonify, session
import mysql.connector
import re
from datetime import datetime

app = Flask(__name__)

# Chatbot route
@app.route("/chatbot")
def chatbot():
    return render_template('chatbot.html')

# Chatbot API endpoint
@app.route("/chat", methods=['POST'])
def chat():
    user_message = request.json.get('message', '').lower()
    
    # Get response from chatbot logic
    response = get_chatbot_response(user_message)
    
    return jsonify({'response': response})

def get_chatbot_response(message):
    """
    Rule-based chatbot that understands user intent and queries database
    """
    
    # Greeting patterns
    if re.search(r'\b(hi|hello|hey|good morning|good evening)\b', message):
        return "Hello! Welcome to Stadium Ticket Booking System. How can I help you today? You can ask me about:\n• Available stadiums\n• Booking seats\n• Parking information\n• Food options\n• Your bookings"
    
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
    return "I'm not sure I understand. Could you please rephrase? You can ask me about stadiums, seats, parking, food, or your bookings."

def get_stadium_info():
    """Get list of available stadiums"""
    try:
        conn = mysql.connector.connect(
            user='root', 
            password='', 
            host='localhost', 
            database='stadiumbook', 
            charset='utf8'
        )
        cur = conn.cursor()
        cur.execute("SELECT name, address FROM stadium LIMIT 5")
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
        conn = mysql.connector.connect(
            user='root', 
            password='', 
            host='localhost', 
            database='stadiumbook', 
            charset='utf8'
        )
        cur = conn.cursor()
        cur.execute("SELECT mname, date, sname, stype, seat, price FROM addseat LIMIT 5")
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
            response += "To book, please visit our booking page or tell me which match you're interested in!"
            return response
        else:
            return "Currently, no seats are available. Please check back later or contact stadium management."
    except Exception as e:
        return "Sorry, I'm having trouble accessing seat information right now."

def get_parking_info():
    """Get parking information"""
    try:
        conn = mysql.connector.connect(
            user='root', 
            password='', 
            host='localhost', 
            database='stadiumbook', 
            charset='utf8'
        )
        cur = conn.cursor()
        cur.execute("SELECT sname, name, slot, price FROM parking LIMIT 5")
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
        conn = mysql.connector.connect(
            user='root', 
            password='', 
            host='localhost', 
            database='stadiumbook', 
            charset='utf8'
        )
        cur = conn.cursor()
        cur.execute("SELECT name1, name, price FROM food LIMIT 5")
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
        conn = mysql.connector.connect(
            user='root', 
            password='', 
            host='localhost', 
            database='stadiumbook', 
            charset='utf8'
        )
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

# Add this route to your existing project.py file