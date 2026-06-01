from flask import Flask, jsonify

# Initialize the Flask application
app = Flask(__name__)

# Define the endpoint (the URL path) and the HTTP method
@app.route('/hello', methods=['GET'])
def hello_world():
    # Return a JSON response and an HTTP 200 Success status code
    return jsonify({"message": "Hello, World!"}), 200

# Run the server locally on port 5000
if __name__ == '__main__':
    app.run(port=5000)