from flask import Flask, request
from flask_restful import Resource, Api
from flasgger import Swagger

app = Flask(__name__)
api = Api(app)
swagger = Swagger(app)

movie_portal = [
    {
        "playlist_id": 1,
        "playlist_name": "datenight",
        "movie_list": [
            {"id": 1, "name": "The Notebook"},
            {"id": 2, "name": "50 First Dates"},
            {"id": 3, "name": "A Walk to Remember"}
        ]
    },
    {
        "playlist_id": 2,
        "playlist_name": "action",
        "movie_list": [
            {"id": 4, "name": "Die Hard"},
            {"id": 5, "name": "Mad Max: Fury Road"},
            {"id": 6, "name": "John Wick"}
        ]
    },
    {
        "playlist_id": 3,
        "playlist_name": "comedy",
        "movie_list": [
            {"id": 7, "name": "Superbad"},
            {"id": 8, "name": "Step Brothers"},
            {"id": 9, "name": "The Hangover"}
        ]
    }
]


class Movie(Resource):
    def get(self):
        """ 
        Get a list of all movies
        ---
        responses:
          200:
            description: A list of movies
        """
        return movie_portal, 200

    def post(self):
        """
        Create a new movie
        ---
        parameters:
          - in: body
            name: movie
            required: true
            schema: 
                id: movie
                required:
                  - name
                  
                properties:
                  name: 
                    type: string
                    description: The name of the movie
                  playlist:
                    type: string
                    description: The name of playlist moive
        responses:
            201:
                description: A new movie created
            400:
                description: Bad request
        """
        new_id = movie_portal[-1]['id'] + 1
        data = request.get_json()
        new_movie = {'id': new_id, 'name': data['name'], 'playlist': data['playlist']}
        movie_portal.append(new_movie)
        return new_movie, 201

class MovieByName(Resource):
    def get(self, name):
        """
        Get a movie by name
        ---
        parameters:
          - name: name
            in: path
            type: string
            required: true
            description: The name of the movie to search
        responses:
          200:
            description: Found a movie
          404:
            description: Movie not found
        """
        for movie in movie_portal:
            if movie['name'].lower() == name.lower():
                return movie, 200
        return {'message': 'Movie not found'}, 404

# Routes 
api.add_resource(Movie, '/movie')
api.add_resource(MovieByName, '/movie/<string:name>')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
