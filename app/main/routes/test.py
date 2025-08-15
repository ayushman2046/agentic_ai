


from flask import Blueprint, Flask, jsonify, request

from app.langchain.invoke_langchain import create_prompt_template, invoke_langchain


test_bp = Blueprint("test", __name__)

@test_bp.route('/test', methods = ['GET'])
def fun_test():
    prompt = """
            what is the current weather in newYork?
            """

    prompt_template = create_prompt_template(prompt, "")
    result = invoke_langchain(prompt_template,{}).content

    return jsonify(result), 200