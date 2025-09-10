from http import HTTPStatus

from fastapi.testclient import TestClient

from fastapi_zero.app import app

client = TestClient(app)


def test_root_deve_retornar_ola_mundo():
    """
    Este teste possui 3 etapas (AAA)
    -A: Arrange  (Arranjo)
    -A: Act      (Agir ou acionar o que será testado) (SUT-system under test)
    -A: Assert   (Garantir que o que foi testado é o que se espera)
    """

    # Arranjo
    client = TestClient(app)
    # Age ou aciona a coisa que vai ser testada (SUT)
    response = client.get('/')

    # Assert
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Olá Mundo!'}
