from flask import jsonify, request

from . import app
from .models import Opinion


@app.route('/api/opinions/', methods=['GET'])
def get_opinions():
    opinions = Opinion.query
    title = request.args.get('title')
    if title:
        opinions = opinions.filter(Opinion.title.ilike(f'%{title}%'))

    opinions_list = [opinion.to_dict() for opinion in opinions]
    return jsonify({'opinions': opinions_list}), 200


def add_opinion():
    pass


def get_opinion(id):
    pass


def update_opinion(id):
    pass


def delete_opinion(id):
    pass


def get_random_opinion():
    pass
