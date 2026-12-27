from flask import Blueprint, jsonify, request
from app.models.user import LoginPayload
from pydantic import ValidationError

main_bp = Blueprint('main_bp', __name__)

@main_bp.route('/login', methods=['POST'])
def login():
    try:
        raw_data = request.get_json()
        user_data = LoginPayload(**raw_data)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": "Erro durante a requisição"}), 500
    return jsonify({"message":f"Realizar Login: {user_data.model_dump_json()}"})

@main_bp.route('/products', methods=['GET'])
def get_products():
    return jsonify({"message":"Listagem de produtos"})

@main_bp.route('/products', methods=['POST'])
def create_products():
    return jsonify({"message":"Criar produtos"})

@main_bp.route('/product/<int:product_id>', methods=['GET'])
def get_product_by_id(product_id):
    return jsonify({"message":f"Visualizar produto por id {product_id}"})

@main_bp.route('/product/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    return jsonify({"message":f"Atualizar produto por id {product_id}"})

@main_bp.route('/product/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    return jsonify({"message":f"Deletar produto por id {product_id}"})

@main_bp.route('/sales/upload', methods=['POST'])
def updload_sales(product_id):
    return jsonify({"message":"Upload arquivo de vendas"})

@main_bp.route('/')
def index():
    return jsonify({"message":"Bem vindo ao StyleSync!"})