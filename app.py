from flask import Flask, request, jsonify
from flask_cors import CORS
import math

app = Flask(__name__)
CORS(app)  # This allows your frontend to communicate with the backend

# Basic arithmetic operations
@app.route('/api/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        operation = data.get('operation')
        num1 = float(data.get('num1', 0))
        num2 = float(data.get('num2', 0)) if data.get('num2') is not None else None
        
        result = None
        
        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                return jsonify({'error': 'Cannot divide by zero'}), 400
            result = num1 / num2
        elif operation == 'power':
            result = num1 ** num2
        elif operation == 'sqrt':
            if num1 < 0:
                return jsonify({'error': 'Cannot calculate square root of negative number'}), 400
            result = math.sqrt(num1)
        elif operation == 'percentage':
            result = (num1 / 100) * num2 if num2 is not None else num1 / 100
        else:
            return jsonify({'error': 'Invalid operation'}), 400
        
        return jsonify({
            'result': result,
            'operation': operation,
            'num1': num1,
            'num2': num2
        })
        
    except ValueError:
        return jsonify({'error': 'Invalid number format'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get calculator info
@app.route('/api/info', methods=['GET'])
def get_info():
    return jsonify({
        'name': 'Python Calculator API',
        'version': '1.0.0',
        'operations': ['add', 'subtract', 'multiply', 'divide', 'power', 'sqrt', 'percentage'],
        'description': 'A simple calculator REST API built with Flask'
    })

# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Calculator API is running'})

# Root endpoint to avoid "Not Found" error
@app.route('/', methods=['GET'])
def root():
    return jsonify({
        'message': 'Python Calculator API is running!',
        'instructions': 'Use the HTML frontend to access the calculator',
        'api_endpoints': {
            'calculate': 'POST /api/calculate',
            'health': 'GET /api/health', 
            'info': 'GET /api/info'
        }
    })

if __name__ == '__main__':
    print("Starting Calculator API Server...")
    print("API Endpoints:")
    print("- POST /api/calculate - Perform calculations")
    print("- GET /api/info - Get API information")
    print("- GET /api/health - Health check")
    print("\nServer running on http://localhost:5000")
    app.run(debug=True, port=5000)