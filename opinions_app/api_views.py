from flask import jsonify, request

from opinions_app.views import random_opinion

from . import app, db
from .error_handlers import InvalidAPIUsage
from .models import Opinion


@app.route('/api/opinions/', methods=['GET'])
def get_opinions():
    opinions = Opinion.query
    title = request.args.get('title')
    if title:
        opinions = opinions.filter(Opinion.title.ilike(f'%{title}%'))

    opinions_list = [opinion.to_dict() for opinion in opinions]
    return jsonify({'opinions': opinions_list}), 200


@app.route('/api/opinions/', methods=['POST'])
def add_opinion():
    data = request.get_json()
    if not data or 'title' not in data or 'text' not in data:
        raise InvalidAPIUsage('Поля title и text обязательны')

    opinion = Opinion()
    opinion.from_dict(data)
    db.session.add(opinion)
    db.session.commit()
    return jsonify({'opinion': opinion.to_dict()}), 201


@app.route('/api/opinions/<int:id>/', methods=['GET'])
def get_opinion(id):
    opinion = db.session.get(Opinion, id)
    if opinion is None:
        raise InvalidAPIUsage('Мнение не найдено', 404)
    return jsonify({'opinion': opinion.to_dict()}), 200


@app.route('/api/opinions/<int:id>/', methods=['PATCH'])
def update_opinion(id):
    data = request.get_json()
    opinion = db.session.get(Opinion, id)
    if opinion is None:
        raise InvalidAPIUsage('Мнение не найдено', 404)

    opinion.from_dict(data)
    db.session.commit()
    return jsonify({'opinion': opinion.to_dict()}), 200


@app.route('/api/opinions/<int:id>/', methods=['DELETE'])
def delete_opinion(id):
    opinion = db.session.get(Opinion, id)
    if opinion is None:
        raise InvalidAPIUsage('Мнение не найдено', 404)

    db.session.delete(opinion)
    db.session.commit()
    return '', 204


@app.route('/api/opinions/random/', methods=['GET'])
def get_random_opinion():
    opinion = random_opinion()
    if opinion is not None:
        return ({'opinion': opinion.to_dict()}), 200
    raise InvalidAPIUsage('В базе нет мнений', 404)
