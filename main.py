from app import create_app

app = create_app()

if __name__ == '__main__':
    print("Starting app in debug mode")
    app.run(debug=True)
