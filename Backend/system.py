#need to rewrite this 
from flask import Flask, request, jsonify
import recommendation_logic  # Import the recommendation logic from recommendation_logic.py

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    # Get the K-Drama name from the query parameter
    kdrama = request.args.get('kdrama')  
    
    if kdrama:
        # Get recommendations from your recommendation logic
        recommendations = recommendation_logic.recommend(kdrama)  
        
        return jsonify({'recommendations': recommendations})
    else:
        return jsonify({'message': 'No K-Drama provided. Please provide a K-Drama name.'})

if __name__ == '__main__':
    # Run the Flask app
    app.run(debug=True)
