from flask import Flask, request
from db_connection import connect_db, insert_url
from model.custom_url import CustomUrl

def create_app():
    app = Flask(__name__)
    conn = connect_db()
    app.config["db"] = conn
    
    def save_data(data):
        cursor = conn.cursor()
        cursor.execute(insert_url(), data)
        conn.commit()


    @app.route('/shorten-url', methods=['POST'])
    def generate_shortened_url():
        data = request.get_json()
        if not data or not data['original_url']:
            raise TypeError('Request body needs to contain original_url')
        
        custom_url = CustomUrl(original_url= data['original_url'])
        custom_url.generate_shortened_url()
        print(custom_url)
        save_data(data=(custom_url.original_url, custom_url.shortened_url))
        return custom_url.shortened_url

    return app
